"""Transport completion is distinct from factual correctness."""
def completion(text, usage):
    reason = usage.get('finish_reason')
    complete = reason == 'stop' and bool(text.strip())
    return {'complete_response': complete,
            'completion_status': 'complete' if complete else 'incomplete',
            'completion_reason': reason or 'missing_finish_reason',
            'review_status': 'pending_human_review'}

CONCISE = """\nWrite one numbered paragraph per observation, at most 45 words each.
Each paragraph must state the observation, supported interpretation, citation
(or UNVERIFIED for this stage without sources), and remaining gap. No introduction,
conclusion, repeated raw evidence, or extra recommendations. Finish all observations.
"""
