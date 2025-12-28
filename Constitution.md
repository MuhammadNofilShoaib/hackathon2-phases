# Hackathon II – Phase I Constitution
## Project: The Evolution of Todo – In-Memory Python CLI App

### 1. Vision
This project demonstrates the evolution of a todo application from a basic in-memory Python console app to an AI-powered, cloud-native system. Phase I focuses on implementing the **Basic Level features** using **Spec-Driven Development** with Claude Code.

### 2. Rules
- **No manual coding** is allowed. All Python code is generated using Claude Code based on specifications.
- All **specifications** are saved in `/specs_history`.
- All **Python source code** is stored in `/src`.
- Follow clean code principles: modular functions, proper naming, readable structure.
- Unique IDs are assigned to tasks for identification.
- Confirmation messages are printed for all operations (add, update, delete, complete).
- This Constitution file must be included in the GitHub repository for Phase I submission.

### 3. Tech Stack
- Python 3.13+
- Claude Code
- Spec-Kit Plus
- In-memory storage (list/dictionary)

### 4. Features Implemented (Phase I – Basic Level)
1. **Add Task** – Create tasks with title and description
2. **Delete Task** – Remove tasks by ID
3. **Update Task** – Update task details by ID
4. **View Task List** – Display all tasks with status
5. **Mark as Complete** – Toggle task completion status

### 5. Spec-Driven Development Workflow
1. Write **Markdown specification** for each feature in `/specs_history`.
2. Feed specification into Claude Code.
3. Refine the prompt until Claude generates correct Python code.
4. Save Python files in `/src`.
5. Integrate all features in `main.py` and test.
6. Document all Claude Code prompts and iterations in `CLAUDE.md`.

### 6. File Structure
/Hackathon2
│
├── src/ # Python source code files
├── specs_history/ # Markdown specification files
├── Constitution.md # Project constitution (this file)
├── README.md # Setup and instructions
└── CLAUDE.md # Claude Code workflow documentation

### 7. Notes
- All operations are performed in-memory (no file or database storage).
- Task IDs are generated using UUID to ensure uniqueness.
- The main program `main.py` demonstrates all features with example tasks.
