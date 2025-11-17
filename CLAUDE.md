# CLAUDE.md - AI Assistant Guide for Linx_Analitycs

> **Last Updated:** 2025-11-17
> **Repository:** MaxiSan17/Linx_Analitycs
> **Status:** Early Stage / Initialization Phase

## Table of Contents

1. [Repository Overview](#repository-overview)
2. [Current State](#current-state)
3. [Development Workflow](#development-workflow)
4. [Git Conventions](#git-conventions)
5. [Code Structure Guidelines](#code-structure-guidelines)
6. [AI Assistant Best Practices](#ai-assistant-best-practices)
7. [Future Development Roadmap](#future-development-roadmap)

---

## Repository Overview

### Project Name
**Linx_Analitycs** (Note: "Analytics" is intentionally misspelled in the repository name)

### Purpose
This repository appears to be intended for a data analytics project related to "Linx". The exact scope and requirements are to be determined.

### Repository Information
- **Owner:** MaxiSan17 (maxisantoro2003@gmail.com)
- **Platform:** GitHub
- **Primary Branch:** TBD (currently working on feature branches)
- **Created:** 2025 (based on commit history)

---

## Current State

### Repository Status: **INITIALIZATION PHASE**

The repository is currently in its **earliest stage** with minimal content:

```
/home/user/Linx_Analitycs/
├── .git/               # Git repository metadata
├── README.md           # Basic project title (UTF-16 encoded)
└── CLAUDE.md           # This file - AI assistant guide
```

### What Exists
- ✅ Git repository initialized
- ✅ Initial commit created
- ✅ Basic README.md file
- ✅ CLAUDE.md documentation

### What Doesn't Exist Yet
- ❌ Technology stack not chosen
- ❌ No source code directories
- ❌ No configuration files (.gitignore, package.json, etc.)
- ❌ No build or development scripts
- ❌ No testing framework
- ❌ No CI/CD pipeline
- ❌ No dependencies or package management

---

## Development Workflow

### Branch Strategy

The repository uses a **feature branch workflow** with the following conventions:

#### Branch Naming Convention
```
claude/claude-md-<session-id>-<unique-id>
```

**Example:**
```
claude/claude-md-mi2gx12d6m33yyoy-01Gpg2kKwxwNCi1HyQ6849MP
```

#### Branch Types
- **Main Branch:** TBD (not yet established)
- **Feature Branches:** `claude/*` - Used for AI-assisted development
- **Development Branch:** To be established as project grows

### Workflow Steps

1. **Feature Development**
   ```bash
   # Create or checkout feature branch
   git checkout -b claude/claude-md-<session-id>-<unique-id>

   # Make changes and commit
   git add .
   git commit -m "Descriptive commit message"

   # Push to remote
   git push -u origin claude/claude-md-<session-id>-<unique-id>
   ```

2. **Commit Message Format**
   Use clear, descriptive commit messages:
   - **Good:** "Add user authentication module with JWT support"
   - **Good:** "Fix data parsing error in analytics pipeline"
   - **Bad:** "Update files"
   - **Bad:** "Changes"

3. **Pull Request Process**
   - Create PR from feature branch to main branch
   - Include clear description of changes
   - Reference any related issues
   - Wait for review before merging

---

## Git Conventions

### Critical Git Operations

#### Pushing Changes
```bash
# ALWAYS use -u flag for first push
git push -u origin <branch-name>

# IMPORTANT: Branch must start with 'claude/' and end with matching session ID
# Otherwise push will fail with 403 HTTP error
```

#### Network Retry Logic
If network errors occur during git operations:
- Retry up to **4 times** with exponential backoff
- Wait times: 2s, 4s, 8s, 16s
- Applies to: `git push`, `git fetch`, `git pull`

#### Fetching Updates
```bash
# Prefer fetching specific branches
git fetch origin <branch-name>

# For pulling changes
git pull origin <branch-name>
```

### File Encoding Standards

⚠️ **Important:** The existing README.md is encoded in UTF-16 LE with CRLF line endings.

**Going Forward:**
- Use **UTF-8 encoding** for all text files
- Use **LF line endings** (Unix-style) for better cross-platform compatibility
- Consider converting existing files to UTF-8

---

## Code Structure Guidelines

### Recommended Directory Structure

As the project develops, implement this structure:

```
Linx_Analitycs/
├── .github/              # GitHub-specific files
│   └── workflows/        # CI/CD workflows
├── docs/                 # Documentation
│   ├── architecture.md   # System architecture
│   ├── api/              # API documentation
│   └── guides/           # User and developer guides
├── src/                  # Source code
│   ├── analytics/        # Analytics modules
│   ├── data/             # Data processing
│   ├── models/           # Data models
│   ├── utils/            # Utility functions
│   └── main.py|index.js  # Entry point (depends on tech stack)
├── tests/                # Test files
│   ├── unit/             # Unit tests
│   ├── integration/      # Integration tests
│   └── fixtures/         # Test data
├── config/               # Configuration files
├── scripts/              # Build and utility scripts
├── .gitignore            # Git ignore rules
├── README.md             # Project overview and setup
├── CLAUDE.md             # This file
├── CONTRIBUTING.md       # Contribution guidelines
└── LICENSE               # License file
```

### Configuration Files to Add

Depending on chosen tech stack:

**Python Project:**
```
- requirements.txt        # Python dependencies
- setup.py                # Package setup
- pyproject.toml          # Modern Python config
- .python-version         # Python version
- pytest.ini              # Test configuration
```

**JavaScript/TypeScript Project:**
```
- package.json            # Node dependencies and scripts
- tsconfig.json           # TypeScript configuration
- .eslintrc.js            # Linting rules
- .prettierrc             # Code formatting
- jest.config.js          # Test configuration
```

**General:**
```
- .gitignore              # Files to ignore in git
- .editorconfig           # Editor configuration
- .env.example            # Environment variables template
- Dockerfile              # Container configuration
- docker-compose.yml      # Multi-container setup
```

---

## AI Assistant Best Practices

### General Guidelines

1. **Always Check Current State**
   - Run `git status` before making changes
   - Verify you're on the correct branch
   - Check for uncommitted changes

2. **Use TodoWrite Tool**
   - Create task lists for multi-step operations
   - Track progress transparently
   - Mark tasks complete as you finish them

3. **Parallel Tool Execution**
   - Use parallel tool calls when operations are independent
   - Improves efficiency and response time
   - Example: Reading multiple files simultaneously

4. **File Operations**
   - Prefer specialized tools (Read, Edit, Write) over bash commands
   - Always read files before editing them
   - Use Edit tool for modifying existing files
   - Only create new files when absolutely necessary

5. **Security Considerations**
   - Never commit secrets or credentials
   - Check for OWASP top 10 vulnerabilities
   - Validate and sanitize user inputs
   - Use environment variables for sensitive data

### Project-Specific Guidelines

#### Technology Stack Selection

When helping establish the technology stack, consider:

1. **Project Requirements**
   - What type of analytics? (Business, data science, web analytics)
   - Scale requirements (small dataset vs. big data)
   - Real-time vs. batch processing

2. **Common Stacks for Analytics**

   **Option A: Python Data Stack**
   ```
   - Python 3.10+
   - Pandas (data manipulation)
   - NumPy (numerical computing)
   - Matplotlib/Seaborn (visualization)
   - Jupyter (interactive analysis)
   - FastAPI/Flask (API if needed)
   ```

   **Option B: JavaScript/TypeScript Stack**
   ```
   - Node.js
   - TypeScript
   - D3.js (visualization)
   - Express.js (backend)
   - React/Next.js (frontend)
   ```

   **Option C: Full Stack Analytics**
   ```
   - Backend: Python (FastAPI) + PostgreSQL
   - Frontend: React + Chart.js
   - Data Processing: Pandas, Apache Spark
   - Deployment: Docker + Kubernetes
   ```

#### Code Quality Standards

Implement these standards as code is added:

```markdown
1. **Code Style**
   - Follow language-specific style guides (PEP 8 for Python, Airbnb for JS)
   - Use consistent naming conventions
   - Add meaningful comments for complex logic
   - Keep functions small and focused (single responsibility)

2. **Testing**
   - Aim for 80%+ code coverage
   - Write unit tests for all business logic
   - Add integration tests for critical workflows
   - Include test data fixtures

3. **Documentation**
   - Document all public APIs
   - Include docstrings for functions and classes
   - Keep README.md updated
   - Add inline comments for complex algorithms

4. **Performance**
   - Profile code for bottlenecks
   - Optimize database queries
   - Use caching where appropriate
   - Consider async operations for I/O-bound tasks
```

### Common Tasks Reference

#### Setting Up .gitignore

```bash
# Create .gitignore based on project type
# For Python:
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.env

# IDEs
.vscode/
.idea/
*.swp

# Data files (adjust as needed)
*.csv
*.xlsx
data/raw/
data/processed/

# Notebooks
.ipynb_checkpoints/

# OS
.DS_Store
Thumbs.db
EOF
```

#### Initializing a Python Project

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Create requirements.txt
cat > requirements.txt << 'EOF'
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
pytest>=7.3.0
EOF

# Install dependencies
pip install -r requirements.txt
```

#### Initializing a Node.js Project

```bash
# Initialize package.json
npm init -y

# Install common dependencies
npm install express dotenv

# Install dev dependencies
npm install --save-dev typescript @types/node jest eslint prettier

# Create tsconfig.json
npx tsc --init
```

### Error Handling Patterns

When encountering errors:

1. **Read Error Messages Carefully**
   - Don't ignore warnings
   - Check stack traces for root cause
   - Look for common issues (missing dependencies, file permissions)

2. **Systematic Debugging**
   - Isolate the problem
   - Test assumptions
   - Check recent changes
   - Verify environment setup

3. **Network/Git Errors**
   - Implement retry logic (up to 4 times, exponential backoff)
   - Check branch naming conventions
   - Verify remote access
   - Ensure credentials are valid

---

## Future Development Roadmap

### Phase 1: Project Initialization (Current)
- [ ] Define project scope and requirements
- [ ] Choose technology stack
- [ ] Create directory structure
- [ ] Add .gitignore and configuration files
- [ ] Expand README.md with proper documentation
- [ ] Set up development environment

### Phase 2: Core Development
- [ ] Implement core analytics functionality
- [ ] Set up data ingestion pipeline
- [ ] Create data models and schemas
- [ ] Build API endpoints (if applicable)
- [ ] Add visualization capabilities

### Phase 3: Testing & Quality
- [ ] Write unit tests
- [ ] Add integration tests
- [ ] Set up code coverage reporting
- [ ] Implement linting and formatting
- [ ] Add pre-commit hooks

### Phase 4: Documentation
- [ ] Create API documentation
- [ ] Write user guides
- [ ] Add architecture diagrams
- [ ] Create contribution guidelines
- [ ] Document deployment process

### Phase 5: DevOps
- [ ] Set up CI/CD pipeline
- [ ] Add automated testing
- [ ] Implement deployment automation
- [ ] Set up monitoring and logging
- [ ] Create Docker containers

---

## Quick Reference

### Essential Commands

```bash
# Check status
git status

# Create and checkout new branch
git checkout -b claude/claude-md-<session-id>-<unique-id>

# Stage all changes
git add .

# Commit with message
git commit -m "Your descriptive message"

# Push to remote (first time)
git push -u origin <branch-name>

# Push subsequent changes
git push

# View commit history
git log --oneline -10

# Check current branch
git branch --show-current
```

### File Operations

```bash
# List files
ls -la

# Find files by pattern
find . -name "*.py"

# Search in files
grep -r "search term" .

# View file contents
cat filename.txt
```

### Python Quick Start

```bash
# Create virtual environment
python -m venv venv

# Activate
source venv/bin/activate

# Install packages
pip install package-name

# Freeze dependencies
pip freeze > requirements.txt

# Run Python script
python script.py
```

### Node.js Quick Start

```bash
# Initialize project
npm init -y

# Install package
npm install package-name

# Install dev dependency
npm install --save-dev package-name

# Run script from package.json
npm run script-name

# Start development server
npm run dev
```

---

## Additional Resources

### Documentation Standards
- Keep CLAUDE.md updated with major changes
- Document all architectural decisions
- Maintain changelog for releases
- Use markdown for all documentation

### Code Review Checklist
- [ ] Code follows project style guide
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No security vulnerabilities
- [ ] No hard-coded credentials
- [ ] Performance considerations addressed
- [ ] Error handling implemented
- [ ] Logging added where appropriate

### Getting Help
- Review existing code and patterns
- Check documentation in `/docs`
- Look for similar implementations
- Ask clarifying questions before implementing
- Consider edge cases and error scenarios

---

## Notes for AI Assistants

### When Working on This Repository:

1. **Always start by checking git status** to understand current state
2. **Use TodoWrite** for any non-trivial tasks (3+ steps)
3. **Read files before editing** them
4. **Commit frequently** with descriptive messages
5. **Push to the correct branch** (must start with `claude/`)
6. **Ask for clarification** if requirements are unclear
7. **Follow security best practices** (no secrets in code)
8. **Test changes** before committing
9. **Update documentation** when making significant changes
10. **Keep this CLAUDE.md file updated** as the project evolves

### Repository Naming Note

The repository name "Linx_Analitycs" contains a spelling variation of "Analytics". This is intentional and should be preserved. However, in code and documentation, use correct spelling ("Analytics") unless referring to the repository itself.

---

**Last Updated:** 2025-11-17
**Maintained By:** AI Assistants working on this repository
**Update Frequency:** With each significant project change
