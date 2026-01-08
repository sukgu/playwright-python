# Playwright Python BDD Project

This project demonstrates end-to-end UI automation for a sample e-commerce web application (SauceDemo) using Playwright, Pytest, and BDD (Behavior-Driven Development) with pytest-bdd. It also supports AI-powered code assistance and agent-based automation via GitHub Copilot and compatible AI tools.

---

## Project Structure

```
playwright-python/
├── conftest.py                # Pytest and Playwright fixtures
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
├── report.json                # Test report output (JSON)
├── features/                  # Gherkin feature files (BDD scenarios)
│   ├── add_to_cart.feature
│   └── login.feature
├── pages/                     # Page Object Model classes
│   ├── __init__.py
│   ├── home_page.py
│   ├── login_page.py
│   └── products_page.py
├── step_defs/                 # Step definitions for BDD scenarios
│   ├── test_add_to_cart_steps.py
│   └── test_login_steps.py
└── tests/                     # (Optional) Additional test scripts
```

---

## Setup Instructions

1. **Clone the repository**
   ```sh
   git clone https://github.com/sukgu/playwright-python.git
   cd playwright-python
   ```

2. **Create and activate a virtual environment**
   ```sh
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   playwright install
   ```

---

## Running Tests

- **All tests (including BDD scenarios):**
  ```sh
  pytest
  ```
- **Run with HTML report:**
  ```sh
  pytest --html=report.html
  ```
- **Run specific feature/scenario:**
  ```sh
  pytest features/login.feature
  ```

---

## Project Details

### Features & Scenarios
- **BDD**: Gherkin feature files in `features/` describe user stories and acceptance criteria.
- **Step Definitions**: Python step implementations in `step_defs/` map Gherkin steps to Playwright actions.
- **Page Objects**: All selectors/locators are defined as class-level attributes in `pages/` for maintainability.

### Example Feature: Login
See `features/login.feature` and `step_defs/test_login_steps.py` for a full login scenario.

### Example Feature: Add to Cart
See `features/add_to_cart.feature` and `step_defs/test_add_to_cart_steps.py` for cart functionality.

---


## Using AI and AI Agents

This project is designed to work seamlessly with AI-powered code assistants and agents, such as GitHub Copilot (GPT-4.1) in VS Code:

- **AI Code Suggestions**: As you write or edit code, Copilot provides context-aware suggestions for Python, Playwright, and BDD patterns.
- **AI Agents**: You can use Copilot Chat or similar agents to:
  - Refactor code (e.g., move locators to class attributes)
  - Generate new test scenarios or step definitions
  - Explain code, debug errors, or automate repetitive tasks
  - Generate documentation or README files
- **How to Use**:
  - Open the project in VS Code with Copilot enabled.
  - Use the Copilot Chat panel to ask for code changes, explanations, or automation.
  - Accept, modify, or reject suggestions as needed.

---

## .github/agents Directory

This project includes a set of specialized AI agents located in `.github/agents/` to automate and streamline the BDD test development workflow:

- **Test Creator.agent.md**: Creates BDD-styled test cases based on user scenarios for pytest-bdd. Given a user story or feature description, it generates the corresponding Gherkin feature files and step definition stubs, following best practices for BDD and pytest-bdd.

- **Step Def Implementor.agent.md**: Implements the logic inside step definitions for BDD-styled test cases using the pytest-bdd framework, based on provided Gherkin feature files. It generates Python code for step definitions, ensuring best practices and use of the Page Object Model.

- **Test Orchestrator.agent.md**: Acts as the main agent to orchestrate the entire test automation process. It coordinates the Test Creator, Step Def Implementor, and Test Runner agents to create, implement, and validate BDD test cases from user scenarios.

- **Test Runner And Fix Issues.agent.md**: Runs the tests and iteratively fixes any errors until all tests pass. It analyzes test results, applies code changes, and ensures the codebase is stable and all tests are successful.

Each agent is described in its respective `.agent.md` file, including its purpose, tools used, and workflow. These agents can be invoked individually or as part of an orchestrated workflow to automate the creation, implementation, and maintenance of BDD test cases in this project.

---

## Images for Reference

![alt text](image-1.png)

![alt text](image-2.png)

## Customization & Extensibility
- Add new feature files in `features/` and corresponding step definitions in `step_defs/`.
- Add or update page objects in `pages/` for new UI components.
- Integrate with CI/CD by running `pytest` in your pipeline.

---

## Troubleshooting
- Ensure all dependencies are installed and the virtual environment is activated.
- If browsers are missing, run `playwright install`.
- For Playwright or pytest-bdd issues, consult the official documentation or use Copilot Chat for help.

---

## License
This project is for educational and demonstration purposes. Adapt as needed for your organization.
