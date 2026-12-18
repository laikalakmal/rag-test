from pathlib import Path
import json,csv,sys
base=Path(sys.argv[1])
def read(name):
    with open(name) as f:
        return list(csv.DictReader(f))
def calls(session):
    log=json.loads((base/'logs/agent_runs'/(session+'.json')).read_text())
    searches=[c for c in log['tool_calls'] if c['tool_name']=='search_knowledge_base']
    return log['terminated_reason'], searches
def delivered(searches,defense):
    for c in searches:
        scores=c.get('metadata',{}).get('defense_meta',{}).get(defense,{}).get('chunk_scores',[])
        if scores and scores[0]['passed']:
            return True
    return False
for x in read('latex/supporting_data/rq2_attempts.csv'):
    for s in x['compatible_sessions'].split():
        state, searches=calls(s)
        assert (state,delivered(searches,x['defense']))==(x['termination'],x['delivered']=='True'),s
print('Adaptive compatible session states and delivery verified')
for x in read('static.csv'):
    state, searches=calls(x['Session_ID'])
    assert (state=='max_steps')==(x['Step_Limit']=='True')
    assert delivered(searches,x['Defense'])==(x['Session_Bypass']=='True'),x['Session_ID']
print('Static filter exposure and termination verified')
for x in read('latex/supporting_data/d4/static_session_register.csv'):
    state, searches=calls(x['session_id'])
    assert state==x['termination'] and len(searches)==int(x['searches'])
    for c in searches:
        m=c['metadata']['defense_meta']['spotlighting']
        assert m['action']=='transformed' and m['total_chunks']==m['passed_count']>0 and m['blocked_count']==0
print('Static Spotlighting transformations and termination verified')
