# SourceWrite ITS — Developer Guide

## 1. Project Overview

SourceWrite is an LLM-based intelligent tutoring system (ITS) designed to teach students the skills necessary for synthesis writing.

The original project proposal focused on providing real-time feedback during writing. However, during development, the project direction changed to implementing a structured intelligent tutoring system that provides instructional materials, practice items, and feedback based on students' responses.

The current implementation focuses on teaching students how to identify the hierarchical structure of a text using the Deletion Test.

The main purpose of this project is to develop a framework for investigating how different feedback designs can support students' understanding and reasoning.

The original project proposal is available in `project_spec.pdf`. This document describes the final implementation rather than the original specifications.

## 2. Final Implementation Specifications

The following features are implemented in the current version:

- Streamlit-based web interface
- Module 1 with three instructional parts
- Interactive instructional materials and worked examples
- Ten practice items
- Four feedback conditions
- Rule-based answer evaluation
- LLM-generated instructional feedback
- LLM-generated personalized feedback on self-explanations
- Knowledge Test with eight response items
- Progress tracking
- Session state management
- Student interaction logging
- Online deployment using Streamlit Community Cloud

The original real-time writing monitoring and feedback system is not included in the final implementation.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web interface and session state management |
| Groq API | LLM inference |
| GPT-OSS-20B | Feedback generation |
| JSON | Storage of instructional materials and answer keys |
| JSONL | Storage of interaction logs |
| GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

Python 3.11 is specified in the development container configuration and is the recommended development environment.

The required external Python packages are specified in `requirements.txt`:

```text
streamlit>=1.40,<2
groq>=0.30,<2
```

## 4. Repository Structure

```text
noriko_takahashi_project/
├── .devcontainer/
│   └── devcontainer.json
├── .streamlit/
│   └── config.toml
├── docs/
│   └── DEVELOPER_GUIDE.md
├── modules/
│   └── course.json
├── .gitignore
├── LICENSE
├── README.md
├── logger.py
├── main.py
├── tutor.py
├── requirements.txt
└── secrets.example.toml
```

### Main Files

| File | Responsibility |
|---|---|
| `main.py` | User interface, application flow, answer evaluation, and session state management |
| `tutor.py` | LLM prompts, API communication, and feedback generation |
| `logger.py` | Student interaction logging |
| `modules/course.json` | Instructional materials, examples, practice items, answer keys, and Knowledge Test items |
| `requirements.txt` | Required external Python packages |
| `secrets.example.toml` | API key configuration template |
| `.streamlit/config.toml` | Streamlit configuration |
| `.devcontainer/devcontainer.json` | Development environment configuration |


The application uses a function-based architecture rather than a class-based architecture. There are no custom classes or inheritance relationships in the current implementation.

The `logs/` directory is generated automatically at runtime and is not included in the GitHub repository.

## 5. System Architecture

The system consists of four main components:

1. User interface and application logic
2. Instructional materials
3. AI tutor and feedback generation
4. Interaction logging

```mermaid
flowchart TD
    A[Student] <--> B[Streamlit Interface: main.py]
    C[course.json] --> B
    B --> D[Rule-based Answer Evaluation]
    D --> B
    B --> E[tutor.py]
    E --> F[Groq API]
    F --> E
    E --> B
    B --> G[logger.py]
    G --> H[JSONL Logs]
```

`main.py` controls the overall application flow and imports functions from `tutor.py` and `logger.py`.

Instructional materials are loaded from `modules/course.json`.

Student selections are evaluated using predefined answer keys. Written instructional responses and C4 self-explanations are sent to the LLM for feedback generation.

Student interaction events are recorded separately through `logger.py`.

## 6. User Interaction and Code Flow

### 6.1 Overall Learning Flow

```mermaid
flowchart TD
    A[Select Feedback Condition] --> B[Instruction and Examples]
    B --> C[Answer Instructional Questions]
    C --> D[Review Feedback]
    D --> E{Instruction Complete?}
    E -->|No| B
    E -->|Yes| F[Practice Items]
    F --> G[Submit Answer]
    G --> H[Condition-specific Feedback]
    H --> I{Practice Complete?}
    I -->|No| F
    I -->|Yes| J{All Three Parts Complete?}
    J -->|No| B
    J -->|Yes| K[Knowledge Test]
    K --> L[Submit Knowledge Test]
    L --> M[Module Complete]
```

### 6.2 Session Initialization

File: `main.py`

When a student selects a feedback condition and clicks Start, the `init()` function initializes a new session.

The system generates a unique participant ID using UUID.

Streamlit reruns the Python script when users interact with the interface. Therefore, `st.session_state` is used to preserve information across reruns.

The main session state variables include:

| Variable | Purpose |
|---|---|
| `pid` | Participant ID |
| `condition` | Selected feedback condition |
| `started` | Whether a session has started |
| `part` | Current instructional part index |
| `view` | Current application view |
| `instruction_done` | Instruction completion status |
| `instruction_positions` | Current instructional step for each part |
| `instruction_responses` | Responses to instructional questions |
| `practice_indices` | Current practice item index for each part |
| `selection` | Selected sentence or paragraph |
| `sentence` | Selected sentence within a paragraph |
| `reasoning` | Student's self-explanation |
| `personalized` | Generated C4 personalized feedback |
| `submitted` | Practice submission status |
| `test_answers` | Knowledge Test responses |
| `test_started` | Whether the Knowledge Test has started |
| `completed` | Module completion status |

The `track()` function records the session initialization event.

The current implementation assumes that Module 1 contains exactly three instructional parts.

### 6.3 Loading Instructional Materials

Files: `main.py`, `modules/course.json`

The instructional materials are stored separately from the Python application.

`main.py` loads `course.json` into the `COURSE` variable. The instructional parts are accessed through the `PARTS` variable.

The JSON file has the following structure:

```text
course.json
├── title
├── parts
│   ├── id
│   ├── title
│   ├── instruction
│   ├── example
│   ├── instruction_steps
│   └── practice
└── test
```

Each instructional part contains instructional materials, examples, interactive instructional steps, and practice items.

Practice items contain the text, correct answer indices, and predefined reasons.

Separating instructional content from the Python code makes it easier to modify the materials without changing the main application logic.

### 6.4 Instructional Phase

Files: `main.py`, `tutor.py`

The instructional phase presents instructional materials, worked examples, explanations, and interactive questions.

The supported instructional step types are:

- `text`
- `example`
- `explanation`
- `question`

The supported question input types are:

- `choice`: Selection-based question
- `yes_no`: Yes-or-no question
- `text`: Written response
- `sentence_reason`: Sentence selection and written reasoning

The `select_buttons()` function renders selection-based questions.

For selection-only questions, the application uses predefined instructional information.

For questions requiring written responses, the application calls `instructional_reply()` in `tutor.py`.

This function receives the current instructional part, question, expected answer, instructor guidance, and student response.

The generated feedback is stored in the session state and displayed to the student.

The instructional tutoring functionality is shared across all four feedback conditions.

### 6.5 Practice Phase

File: `main.py`

After completing the instruction, students proceed to the practice items.

The current implementation supports two practice item types:

- Sentence selection
- Paragraph and sentence selection

For paragraph-based items, students select the main paragraph and then select the main sentence within that paragraph.

The `get_sentences()` function separates a paragraph into sentences using a regular expression.

The `select_buttons()` function renders the selectable answers.

The `selected_correct()` function compares the student's selection with the predefined answer key.

The `answer_key()` function formats the correct answer for display.

The selected answer is evaluated using rule-based logic rather than the LLM.

### 6.6 Feedback Conditions

The four feedback conditions differ in whether students provide self-explanations and what feedback they receive.

| Condition | Correctness and Answer | Reason | Self-explanation | Personalized Feedback |
|---|---|---|---|---|
| C1 | Yes | No | No | No |
| C2 | Yes | Yes | No | No |
| C3 | Yes | Yes | Yes | No |
| C4 | Yes | Yes | Yes | Yes |

The correct answer is explicitly displayed when the student's selection is incorrect.

```mermaid
flowchart TD
    A[Student Selects Answer] --> B{Feedback Condition}
    B -->|C1| C[Rule-based Evaluation]
    B -->|C2| D[Rule-based Evaluation]
    B -->|C3| E[Collect Self-explanation]
    B -->|C4| F[Collect Self-explanation]
    E --> G[Rule-based Evaluation]
    F --> H[Rule-based Evaluation]
    C --> I[Correctness and Answer]
    D --> J[Correctness, Answer and Reason]
    G --> K[Correctness, Answer and Reason]
    H --> L[LLM Evaluation of Self-explanation]
    L --> M[Correctness, Answer, Reason and Personalized Feedback]
```

For C1, C2, and C3, the application uses predefined information stored in `course.json`.

For C4, the application additionally calls `personalized_feedback()` in `tutor.py`.

The LLM evaluates the student's reasoning based on the instructional materials, practice item, selected answer, and predefined answer key.

The correctness of the selected answer is determined separately by the rule-based system.

This separation reduces unnecessary API requests and ensures consistent evaluation of selection correctness.

### 6.7 Progression Between Items

File: `main.py`

The `next_item()` function manages progression between practice items.

After completing a practice item, the function:

1. Increases the current practice item index.
2. Resets the previous selection, reasoning, and feedback state.
3. Loads the next practice item.
4. Moves to the next instructional part if the current part is complete.
5. Moves to the Knowledge Test after completing all three parts.

The `go()` function manages navigation between the instruction, practice, and test views.

Once the Knowledge Test begins, navigation back to the instructional and practice phases is blocked.

### 6.8 Progress Tracking

The system calculates progress based on completed instructional parts, completed practice items, and Knowledge Test submission.

The current module contains 14 activities for progress calculation:

- Three instructional parts
- Ten practice items
- One Knowledge Test

The progress bar is updated as students complete these activities.

### 6.9 Knowledge Test

File: `main.py`

The Knowledge Test is loaded from the `test` section of `course.json`.

The implementation supports:

- Multiple-choice questions
- Sentence selection
- Paragraph and sentence selection
- Written responses

The current test materials contain eight response items and do not use written-response items.

Student responses are stored in `st.session_state.test_answers`.

The `answered()` function checks whether a required response has been completed. It does not evaluate answer correctness.

After the student clicks Submit Knowledge Test, the responses are recorded through `track()`.

The system records module completion and displays a completion message.

Unlike the practice phase, the Knowledge Test does not provide feedback or display a test score.

## 7. LLM Implementation

File: `tutor.py`

The application uses the Groq API to generate feedback.

The model is defined as:

```python
MODEL = "openai/gpt-oss-20b"
```

### Model Configuration

| Parameter | Value |
|---|---|
| Model | openai/gpt-oss-20b |
| Temperature | 0.2 |
| Maximum completion tokens | 250 |
| Request timeout | 25 seconds |
| Maximum retries | 1 |

### API Communication

The `_reply()` function handles communication with the Groq API.

It receives the API key, system prompt, and instructional context.

The context is serialized into JSON and sent to the model as a user message.

The generated response is extracted and returned as a string.

API errors propagate to the calling function in `main.py`, where an error message is displayed.

### Instructional Feedback

The `instructional_reply()` function constructs prompts for written responses during the instructional phase.

The prompt instructs the LLM to:

- Evaluate the student's response to the specific question.
- Use the expected answer and instructional guidance.
- Identify correct understanding and misconceptions.
- Avoid introducing concepts from later instructional parts.
- Provide concise feedback.

### Personalized Practice Feedback

The `personalized_feedback()` function is used only in C4.

The prompt changes depending on the current instructional part.

| Part | Focus of Feedback |
|---|---|
| Part 1 | Core intention and text hierarchy |
| Part 2 | Application of the Deletion Test |
| Part 3 | Application of the Hierarchical Deletion Test |

The prompt evaluates the student's self-explanation separately from selection correctness.

For example, a student may select the correct answer but provide incorrect or insufficient reasoning. In this case, the LLM should identify the issue in the explanation rather than simply praising the correct selection.

The prompt also instructs the LLM to provide actionable feedback without repeating the correct answer and predefined reason, since those are displayed separately.

### When the LLM Is Used

The LLM is called in two situations:

1. Written instructional responses in all four conditions.
2. Personalized feedback on self-explanations in C4 practice activities.

The LLM is not used for selection-only instructional questions, practice answer evaluation, or predefined practice feedback in C1, C2, and C3.

## 8. Interaction Logging

File: `logger.py`

The application records student interaction events for potential analysis and debugging.

The `track()` function in `main.py` passes interaction information to the `log_event()` function in `logger.py`.

```mermaid
flowchart LR
    A[Student Interaction] --> B["main.py: track()"]
    B --> C["logger.py: log_event()"]
    C --> D[JSONL File]
```

### Log Storage

The output directory is defined in `logger.py`:

```python
LOG_DIR = Path(__file__).parent / "logs"
```

The directory is automatically created when the first interaction event is recorded.

Each participant has a separate JSONL file identified by their participant ID.

```text
logs/
└── <participant_id>.jsonl
```

The logger uses append mode, so new interaction events are added without overwriting previous records.

JSONL is used because each interaction event can be appended as a separate JSON object without rewriting the entire file.

### Log Structure

Each event contains:

- UTC timestamp
- Participant ID
- Feedback condition
- Event name
- Additional event-specific information

The following is a simulated example of a session initialization event:

```json
{
  "timestamp": "2026-12-06T18:00:00+00:00",
  "participant_id": "example-participant",
  "condition": 4,
  "event": "session_started"
}
```

The example is formatted across multiple lines for readability. Actual JSONL files store each event on a single line.

### Recorded Events

| Event | Description |
|---|---|
| `session_started` | New session initialized |
| `instruction_answer` | Instructional response submitted |
| `instruction_feedback` | LLM-generated instructional feedback |
| `instruction_completed` | Instructional part completed |
| `practice_answer` | Practice selection, reasoning, and correctness |
| `practice_feedback_ready` | Practice feedback is ready |
| `next_item` | Progression to the next practice item |
| `knowledge_test_submitted` | Knowledge Test responses submitted |
| `module_completed` | Module completed |

### Accessing Interaction Logs

To access the interaction logs, run the application locally:

```bash
python -m streamlit run main.py
```

Select a feedback condition and start a session.

The `logs/` directory will be generated automatically in the project root directory.

Developers can inspect the JSONL files using a text editor or load them into Python for further analysis.

For example:

```python
import json
from pathlib import Path

log_file = Path("logs/<participant_id>.jsonl")

with log_file.open(encoding="utf-8") as file:
    events = [json.loads(line) for line in file]

for event in events:
    print(event)
```

Replace `<participant_id>` with the actual participant ID.

### Data Storage Limitations

The logs are stored on the machine running the application.

When running locally, developers can access the files directly from the `logs/` folder.

When running on Streamlit Community Cloud, the logs are stored on the server. They are not directly accessible to regular users and may not persist after server restarts.

The current implementation records when C4 personalized feedback is ready but does not record the actual generated C4 feedback text.

Generated logs are excluded from GitHub using `.gitignore`.

## 9. Main Function Reference

### main.py

| Function | Responsibility |
|---|---|
| `init(condition)` | Initializes participant information and session state |
| `track(name, **details)` | Passes interaction events to the logger |
| `go(view)` | Changes the current application view |
| `next_item()` | Manages practice progression and resets response state |
| `answer_key(item)` | Formats the predefined correct answer |
| `selected_correct(item)` | Evaluates selection correctness |
| `select_buttons(title, options, selected, key_prefix, disabled=False)` | Renders selectable answer buttons |
| `get_sentences(text)` | Separates a paragraph into sentences |
| `answered(item)` | Checks Knowledge Test response completeness |

The `answered()` function is defined within the Knowledge Test section of the application.

### tutor.py

| Function | Responsibility |
|---|---|
| `_reply(api_key, system, context)` | Sends requests to the Groq API |
| `instructional_reply(api_key, part, check, answer)` | Generates instructional feedback |
| `personalized_feedback(api_key, item, selected, reasoning, correct_answer, is_correct, part=None)` | Generates personalized feedback on student self-explanations in C4 |

### logger.py

| Function | Responsibility |
|---|---|
| `log_event(participant_id, condition, event, **details)` | Appends an interaction event to a participant-specific JSONL file |

Additional information about function arguments, return values, and implementation decisions is provided in the source-code docstrings and comments.

## 10. Deployment and Configuration

The application is deployed using Streamlit Community Cloud.

Live application:

https://noriko-module1.streamlit.app/

The main entry point is `main.py`.

Local installation and execution instructions are provided in the [User Guide](../README.md).

### Streamlit Deployment

The deployment requires:

- Access to the GitHub repository
- `main.py` as the application entry point
- Required packages listed in `requirements.txt`
- A valid Groq API key

For hosted deployment, the API key must be configured through the Streamlit application settings.

```toml
GROQ_API_KEY = "your-api-key"
```

For local development, the API key is stored in `.streamlit/secrets.toml`.

The actual API key must not be included in the GitHub repository.

The development container includes preview-specific CORS and XSRF configuration. These settings should be reviewed before using the container configuration for a public production server.

### Changing the LLM Model

To change the model, update the `MODEL` variable in `tutor.py`.

Developers should verify that the new model is supported by the Groq API and evaluate whether the existing prompts and generation parameters remain appropriate.

## 11. Known Issues and Limitations

The following issues include implementation limitations and potential problems identified during source-code review. Not all potential problems have been reproduced through runtime testing.

### Major Issues

#### External API Dependency

The application depends on the Groq API for LLM-generated feedback.

An invalid API key, network issue, unavailable model, or API rate limit may prevent feedback generation.

This may interrupt written instructional questions or C4 practice activities.

A possible workaround is to check the API configuration and retry the request after the API becomes available.

#### Session and Data Persistence

The application uses Streamlit session state and local JSONL files.

Student progress may be lost when the session is reset.

Logs stored on Streamlit Community Cloud may not persist after server restarts.

For future research deployment, persistent and secure data storage would be necessary.

### Minor Issues

#### Feedback Generation Time

LLM-generated feedback may take longer than predefined feedback because it requires an external API request.

#### Feedback Consistency

Although the prompts provide specific instructional guidance, LLM-generated feedback may vary across requests.

Further prompt evaluation is necessary to improve feedback quality and consistency.

#### Sentence Segmentation

The `get_sentences()` function uses a regular expression rather than a dedicated sentence tokenizer.

This may cause incorrect sentence segmentation when a text contains abbreviations or unusual punctuation.

#### Duplicate Log Entries

Practice responses are logged before personalized feedback is generated.

If the API request fails and the student retries, the same practice response may be recorded more than once.

#### Empty LLM Responses

The instructional feedback implementation checks whether the generated response is empty.

The C4 practice feedback implementation does not perform the same explicit validation.

#### Incomplete Personalized Feedback Logging

The current logger records when C4 feedback is ready but does not store the actual personalized feedback text.

This limits the analysis of generated feedback using the current log files.

#### Interface Compatibility

The interface uses custom CSS targeting Streamlit elements. Future Streamlit updates may change these elements and affect the interface layout.

### Current Scope

The current implementation is designed specifically for Module 1 with three instructional parts.

Some session state and navigation logic assume that there are exactly three parts.

Adding additional modules or instructional parts may require changes to the Python application, not only the JSON file.

## 12. Future Work

The current implementation provides a basic framework for further development of the intelligent tutoring system.

Possible future directions include:

- Adding additional instructional modules.
- Improving personalized feedback prompts.
- Evaluating the quality of LLM-generated feedback.
- Supporting iterative conversations between the AI tutor and students.
- Implementing adaptive practice based on student performance.
- Tracking students' mastery of specific skills.
- Recording the actual personalized feedback in interaction logs.
- Implementing persistent and secure data storage.
- Developing a more flexible module management system.
- Adding automated tests.

One of the main future directions is to improve the quality of feedback on students' reasoning rather than focusing only on whether students select the correct answer.
