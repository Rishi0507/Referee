# Referee

**Referee** is a benchmarking framework for evaluating AI agent architectures. It provides a standardized task suite, an automated grading harness, and a consistent methodology for comparing agent implementations such as LangGraph, CrewAI, AutoGen, and custom control loops under identical conditions.

The framework emphasizes measurable outcomes over qualitative assessment. Performance is evaluated using reproducible metrics including correctness, execution efficiency, cost, and failure characteristics.

## Model Scope

Referee is designed to evaluate both hosted and local language models. A primary focus of this project is benchmarking agent performance on smaller, locally deployable models, including:

- Qwen family models such as Qwen3-1.7B  
- Gemma family models  
- Other open-weight models runnable on consumer hardware  

Evaluations on local models allow analysis of how agent architectures perform under constrained compute, limited context windows, and lower baseline model capability. This provides a more realistic measure of system design quality independent of large-scale proprietary model advantages.

## Project Status

The current version includes:

- A benchmark suite with 40 tasks  
- A working evaluation harness  
- Validation against a mock agent  

No external agent frameworks have been integrated yet.

## Repository Structure

| Component       | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| `tasks.json`   | Benchmark definition including prompts, constraints, and ground truth       |
| `harness.py`   | Evaluation pipeline for task execution, grading, and result logging         |
| `results.jsonl`| Output file containing structured evaluation results per task               |

## Benchmark Specification (`tasks.json`)

The benchmark consists of 40 tasks distributed across four domains:

| Domain                | Description                                                                 |
|----------------------|-----------------------------------------------------------------------------|
| Tool Use and Booking | Resource search, filtering, and reservation under constraints               |
| Data Extraction      | Structured and semi-structured document parsing                            |
| Debugging            | Code correction validated by test cases                                     |
| Multi-step Planning  | Scheduling, routing, and constrained optimization tasks                     |

Each task includes:

| Field           | Description                                                                 |
|-----------------|-----------------------------------------------------------------------------|
| Task ID         | Unique identifier                                                           |
| Domain          | Task category                                                               |
| Difficulty      | Easy, medium, or hard                                                       |
| Prompt          | Input provided to the agent                                                 |
| Tools           | Allowed tool interfaces                                                     |
| Data Reference  | Associated mock data                                                        |
| Checker Type    | Grading method                                                              |
| Ground Truth    | Expected output                                                             |

Supported checker types:

- `exact_match`  
- `numeric_tolerance`  
- `regex_match`  
- `set_match`  
- `unit_test` (planned)  
- `structured_match` (planned)  

## Evaluation Harness (`harness.py`)

The harness executes a three-stage pipeline:

1. **Task Execution**  
   Each task prompt is sent to the agent interface.

2. **Grading**  
   The agent response is evaluated against ground truth using the specified checker.

3. **Logging**  
   Results are recorded in `results.jsonl` with task ID, response, and outcome.

### Current Support

| Checker Type       | Status           |
|-------------------|------------------|
| exact_match        | Implemented      |
| numeric_tolerance  | Implemented      |
| regex_match        | Implemented      |
| set_match          | Implemented      |
| unit_test          | Not implemented  |
| structured_match   | Not implemented  |

The current harness uses a placeholder agent that returns a fixed incorrect response. This setup isolates and validates grading and logging behavior.

## Planned Development

| Phase | Description                                                                 |
|-------|-----------------------------------------------------------------------------|
| 1     | Implement `unit_test` and `structured_match` grading methods                |
| 2     | Expand benchmark to 100 tasks                                               |
| 3     | Build mock datasets and tool simulation environments                        |
| 4     | Define a standardized agent interface                                       |
| 5     | Integrate agent frameworks                                                  |
| 6     | Add execution controls such as timeouts and step limits                     |
| 7     | Introduce structured failure classification                                 |
| 8     | Run repeated evaluations for statistical reliability                        |
| 9     | Develop a results aggregation and visualization layer                       |

## Design Properties

| Property        | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| Reproducibility | Fixed datasets and deterministic grading                                   |
| Objectivity     | Rule-based evaluation without subjective scoring                           |
| Neutrality      | Framework-agnostic evaluation interface                                    |
| Transparency    | Complete logging of inputs, outputs, and evaluation outcomes               |

## Output Format

Each evaluation produces a JSON Lines file (`results.jsonl`) with entries of the form:

```json
{
  "task_id": "...",
  "agent_answer": "...",
  "result": "pass" | "fail"
}
