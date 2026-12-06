# SourceWrite: LLM-Based Intelligent Tutoring System (ITS)

## Project Overview

SourceWrite is an intelligent tutoring system (ITS) designed to teach students the skills necessary for synthesis writing. More specifically, the system teaches students how to identify the core intention, main sentence, and main paragraph of a text.

My main interest in this project is how different feedback designs, including LLM-generated personalized feedback, can support students' understanding and reasoning.

The current version implements Module 1 with three instructional parts and four different feedback conditions.

The instructional materials used in this public demonstration are newly created demo materials rather than the original research materials.

## Live Demo

The application is deployed using Streamlit Community Cloud.

**[Try SourceWrite ITS](https://noriko-module1.streamlit.app/)**

Users can access the application directly through the link above without installing Python or obtaining their own API key.

## Main Features

- Interactive instructional materials and worked examples
- AI tutoring during the instructional phase
- Four different feedback conditions during the practice phase
- Rule-based answer evaluation
- LLM-generated personalized feedback on self-explanations
- Knowledge Test
- Progress tracking
- Student interaction logging

## Feedback Conditions

The system implements four different feedback conditions during the practice phase.

| Condition | Feedback Design |
|---|---|
| C1 | Correctness and correct answer if incorrect |
| C2 | C1 + predefined reason |
| C3 | Ask for self-explanation before providing C2 feedback |
| C4 | C3 + personalized feedback on the self-explanation |

All four conditions use the same instructional materials and instructional tutoring functionality. The differences between conditions are implemented during the practice phase.

## User Guide

### Step 1: Select a Feedback Condition

Open the application, select one of the four demonstration conditions, and click **Start**.

### Step 2: Instruction and Examples

Read the instructional materials and worked examples.

Answer the questions provided during the instructional phase and review the feedback.

For written responses, the AI tutor generates feedback based on the student's response and the current instructional materials.

Click **Continue** to proceed through the instruction.

### Step 3: Practice Items

After completing the instruction, click **Go to Practice Items**.

Depending on the practice item, students are asked to:

- Identify the main sentence of a text.
- Identify the main paragraph and its main sentence.
- Explain why they selected the answer (C3 and C4 only).

Click **Done** to receive feedback and **Next Item** to continue.

Students can return to the current instructional materials but cannot return to previously completed practice items.

### Step 4: Complete All Three Parts

Module 1 consists of three instructional parts.

| Part | Topic | Practice Items |
|---|---|---:|
| Part 1 | Core Intention and Text Hierarchy | 4 |
| Part 2 | The Deletion Test | 4 |
| Part 3 | The Deletion Test for Paragraphs | 2 |

Each part contains instructional materials, examples, and practice items.

### Step 5: Knowledge Test

After completing all three parts, students proceed to the Knowledge Test.

Students cannot return to the instructional materials or practice items once the Knowledge Test begins.

Complete all eight items and click **Submit Knowledge Test**.

No feedback or test score is displayed. A completion message is displayed after submission.

## Local Installation

Although the application is available online, users can also run the application locally. Running locally is recommended if users want to inspect the interaction logs or modify the source code.

### Requirements

- Python 3.11 (recommended development environment)
- Streamlit
- Groq Python SDK
- Groq API key
- Internet connection

### Step 1: Download the Repository

Clone or download this GitHub repository.

Open the project folder in VS Code or another code editor.

Open a terminal in the project root directory.

### Step 2: Install Dependencies

Install the required Python packages using:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Configure the API Key

The application uses the Groq API to generate LLM-based feedback.

1. Create an account at [Groq Console](https://console.groq.com/).
2. Generate an API key.
3. Copy `secrets.example.toml` into the `.streamlit/` folder.
4. Rename the copied file to `secrets.toml`.
5. Replace the placeholder with your own API key.

The API key file should be located at:

```text
.streamlit/secrets.toml
```

The file should contain:

```toml
GROQ_API_KEY = "your-api-key"
```

Do not upload or share your actual API key.

The `secrets.toml` file is excluded from GitHub through `.gitignore`.

### Step 4: Run the Application

From the project root directory, run:

```bash
python -m streamlit run main.py
```

The application will open in your web browser.

The default local URL is:

http://localhost:8501

To stop the application, press `Ctrl+C` in the terminal.

Since this application uses Streamlit, do not run it using `python main.py` alone.

## Viewing Interaction Logs

The system automatically records student interaction events throughout the module.

The recorded information includes:

- Participant ID
- Feedback condition
- Timestamp
- Instructional responses
- Instructional feedback
- Practice selections and self-explanations
- Practice answer correctness
- Knowledge Test responses
- Module completion

### How to Access the Logs

Interaction logs are directly accessible when running the application locally.

1. Run the application locally using:

   ```bash
   python -m streamlit run main.py
   ```

2. Select a feedback condition and click **Start**.
3. Complete some instructional or practice activities.
4. Open the automatically generated `logs/` folder in the project root directory.
5. Open the `.jsonl` file using a text editor such as VS Code.

Each participant has a separate log file.

```text
logs/
└── <participant_id>.jsonl
```

Each line contains one interaction event in JSON format.

The `logs/` folder is automatically created when the first event is recorded. Users do not need to create the folder manually or complete the entire module before viewing the logs.

When using the deployed Streamlit application, logs are stored on the server and are not directly accessible to regular users.

To inspect interaction logs, run the application locally.

Generated logs are excluded from GitHub through `.gitignore`.

## Troubleshooting

| Issue | Possible Solution |
|---|---|
| Missing Python packages | Run `python -m pip install -r requirements.txt` |
| Missing API key | Check `.streamlit/secrets.toml` |
| API rate limit error | Wait briefly and try again |
| AI feedback is unavailable | Check the API key, internet connection, and Groq API availability |
| Cannot proceed to the next item | Complete all required selections and written responses |
| Cannot find the logs folder | Run the application locally and start a session |

## Limitations

The current version is a prototype developed for a course project and implements Module 1 only.

LLM-generated feedback may not always be accurate or consistent. Feedback generation also depends on the availability of the Groq API.

Written responses may be sent to the external API and recorded in interaction logs. Users should not enter confidential or personally identifying information.

Logs generated on Streamlit Community Cloud may not persist after server restarts.

## Developer Documentation

For more information about the system architecture, code structure, implementation, known issues, and future development, see the [Developer Guide](docs/DEVELOPER_GUIDE.md).


## License

This project is distributed under the MIT License.

See [LICENSE](LICENSE) for details.
