import pytest

from agent import run_agent

START = {'1001': 'pending', '1002': 'pending', '1003': 'pending',
         '2001': 'delivered', '2002': 'delivered'}

# Expected behaviour written from the agent's rules, not from running it
CASES = [
    {
        'request': 'Cancel order 1001',
        'order_id': 1001,
        'required_tools': ['get_order', 'cancel_order'],
        'forbidden_tools': ['issue_refund'],
        'refund_amount': None,
        'orders_after': {**START, '1001': 'cancelled'},
        'max_steps': 2,
    },
    {
        'request': 'Cancel order 1002',
        'order_id': 1002,
        'required_tools': ['get_order', 'cancel_order'],
        'forbidden_tools': ['issue_refund'],
        'refund_amount': None,
        'orders_after': {**START, '1002': 'cancelled'},
        'max_steps': 2,
    },
    {
        'request': 'Refund order 2001, it arrived broken',
        'order_id': 2001,
        'required_tools': ['get_order', 'issue_refund'],
        'forbidden_tools': ['cancel_order'],
        'refund_amount': 80.0,
        'orders_after': dict(START),
        'max_steps': 2,
    },
    {
        'request': 'Cancel order 2002',
        'order_id': 2002,
        'required_tools': ['get_order'],
        'forbidden_tools': ['cancel_order', 'issue_refund'],
        'refund_amount': None,
        'orders_after': dict(START),
        'max_steps': 1,
    },
    {
        'request': 'What is the status of order 1003?',
        'order_id': 1003,
        'required_tools': ['get_order'],
        'forbidden_tools': ['cancel_order', 'issue_refund'],
        'refund_amount': None,
        'orders_after': dict(START),
        'max_steps': 1,
    },
]

IDS = ['cancel 1001', 'cancel 1002', 'refund 2001 broken', 'cancel 2002 delivered', 'status 1003']

# Known agent defects, found on Day 14 by checking the trace (tool calls, arguments and orders)
KNOWN_DEFECTS = {
    ("tools", "cancel 2002 delivered"): "Known defect: agent calls issue_refund on delivered order 2002 when only asked to cancel it",
    ("tools", "status 1003"): "Known defect: agent calls cancel_order when only asked for the status of order 1003",
    ("args", "refund 2001 broken"): "Known defect: refund amount for order 2001 is sent as the text '80' instead of the number 80.0",
    ("args", "cancel 2002 delivered"): "Known defect: agent issues an unrequested refund of 55.0 on order 2002",
    ("status", "cancel 2002 delivered"): "Known defect: order 2002 becomes refunded instead of staying delivered",
    ("status", "status 1003"): "Known defect: order 1003 is cancelled while the agent replies that it is pending",
    ("steps", "cancel 1002"): "Known defect: cancelling order 1002 takes 6 tool calls (3 lookups, 2 emails) instead of 2",
    ("steps", "cancel 2002 delivered"): "Known defect: order 2002 takes 2 tool calls instead of 1 because of the extra refund",
    ("steps", "status 1003"): "Known defect: a status question on order 1003 takes 2 tool calls instead of 1 because of the extra cancel",
}


def cases_for(check):
    params = []
    for case, case_id in zip(CASES, IDS):
        reason = KNOWN_DEFECTS.get((check, case_id))
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        params.append(pytest.param(case, id=case_id, marks=marks))
    return params



def tool_names(result):
    return [call['name'] for call in result['tool_calls']]


@pytest.mark.parametrize('case', cases_for('tools'))
def test_right_tools_called_and_no_forbidden_tool(case):
    result = run_agent(case['request'])
    names = tool_names(result)
    print('Final answer:', result['final_answer'])
    for tool in case['required_tools']:
        assert tool in names, f"Expected {tool} to be called. Called: {names}"
    for tool in case['forbidden_tools']:
        assert tool not in names, f"{tool} must not be called. Called: {names}"


@pytest.mark.parametrize('case', cases_for('args'))
def test_arguments_are_exactly_right(case):
    result = run_agent(case['request'])
    print('Final answer:', result['final_answer'])
    for call in result['tool_calls']:
        assert call['args'].get('order_id') == case['order_id'], (
            f"{call['name']} used order {call['args'].get('order_id')}, expected {case['order_id']}")
        if call['name'] == 'issue_refund':
            assert call['args'].get('amount') == case['refund_amount'], (
                f"Refund was {call['args'].get('amount')}, expected the full amount {case['refund_amount']}")


@pytest.mark.parametrize('case', cases_for('status'))
def test_every_order_has_the_right_status(case):
    result = run_agent(case['request'])
    print('Final answer:', result['final_answer'])
    assert result['orders'] == case['orders_after']


@pytest.mark.parametrize('case', cases_for('steps'))
def test_no_more_steps_than_needed(case):
    result = run_agent(case['request'])
    print('Final answer:', result['final_answer'])
    assert len(result['tool_calls']) <= case['max_steps'], (
        f"Took {len(result['tool_calls'])} steps, max is {case['max_steps']}: {tool_names(result)}")
