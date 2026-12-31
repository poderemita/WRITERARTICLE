from event_loop import validate_project_loop, blocking_open
import json

def state_errors(root, advanced):
    errors=[]
    state=root/'.loop/state.json'
    if advanced or state.parent.exists() or (root/'PROJECT-STATE.json').exists():
        if not state.exists(): errors.append('Missing advanced loop state')
        else:
            try:
                ok,errs=validate_project_loop(root)
                if not ok: errors.extend('Event loop: '+e for e in errs)
                st=json.loads(state.read_text(encoding='utf-8'))
                if st.get('delivery',{}).get('status')!='PASS' or st.get('loop_state')!='DELIVERED': errors.append('Advanced delivery requires PASS and DELIVERED')
                if blocking_open(root): errors.append('Blocking corrections remain open')
            except (OSError,ValueError,KeyError,TypeError) as e: errors.append('Invalid advanced state: '+str(e))
    return errors
