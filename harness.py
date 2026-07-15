import json;
import re;

def giveTaskToAgent(task, agent):
    prompt = task['prompt']
    answer = agent(prompt)
    return answer

def check_answer(task, answer):
    checker = task["checker_type"]
    truth = task["ground_truth"]

    if answer is None:
        return False
    
    if checker == "exact_match":
        return str(answer).strip().lower() == str(truth).strip().lower()
 
    if checker == "numeric_tolerance":
        try:
            value = float(str(answer).replace("$", "").replace(",", "").strip())
        except ValueError:
            return False
        return abs(value - truth["value"]) <= truth["tolerance"]
 
    if checker == "regex_match":
        return bool(re.match(truth, str(answer).strip()))
 
    if checker == "set_match":
        cleaned = str(answer).strip().lower()
        options = [str(t).strip().lower() for t in truth]
        return cleaned in options
    
    return None

def save_result(task_id, answer, passed, filename="results.jsonl"):

    row={
        "task_id": task_id,
        "answer": answer,
        "passed": passed
    }

    with open(filename, "a") as f:
        f.write(json.dumps(row) + "\n")


def fake_agent(prompt):
    return "TR021"


def main():
    with open("tasks.json") as f:
        data = json.load(f)
    tasks = data["tasks"]
 
    # clear old results so we start fresh each run
    open("results.jsonl", "w").close()
 
    passed_count = 0
    total_count = 0
 
    for task in tasks:
        answer = giveTaskToAgent(task, fake_agent)
        passed = check_answer(task, answer)
        save_result(task["task_id"], answer, passed)
 
        total_count += 1
        if passed:
            passed_count += 1
 
        print(f"{task['task_id']:15s} checker={task['checker_type']:18s} passed={passed}")
 
    print(f"\nDone. {passed_count}/{total_count} passed.")
    print("Full results saved to results.jsonl")

if __name__ == "__main__":
    main()