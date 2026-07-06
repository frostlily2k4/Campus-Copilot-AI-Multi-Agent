from agents.learning_agent import explain_topic
from agents.planner_agent import make_plan
from agents.resume_agent import improve_resume

def route_request(user_input):
    text = user_input.lower()

    if "study" in text or "plan" in text or "schedule" in text:
        return make_plan(user_input)

    elif "resume" in text or "cv" in text:
        return improve_resume(user_input)

    else:
        return explain_topic(user_input)