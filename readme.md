# 🤖 Age Calculator App — OpenSpec SDD Version

This branch contains the **Spec-Driven Development (SDD)** implementation of the Age Calculator application using **OpenSpec**.  
The project demonstrates how AI-assisted specification workflows can be used to design and generate application structure and implementation.

---

## 🚀 Features

- User inputs **Date of Birth (DOB)**
- Application calculates **exact age**
- Python-based implementation
- OpenSpec workflow integration
- AI-assisted development process

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| 🐍 Python | Core application logic |
| OpenSpec | Spec-driven workflow |
| VS Code | Development environment |
| Git & GitHub | Version control |

---

## 📂 Files & Folders

```
age-calculator/
├── app.py
├── README.md
├── .gitignore
├── .agent/
└── openspec/
```

---

## ⚙️ OpenSpec Workflow Used

The following workflow was used during development:

**Step 1 — Initialize OpenSpec**
```bash
openspec init
```

**Step 2 — Generate Proposal**
```
/opsx:propose "Create a simple Python age calculator app where user enters date of birth and the app calculates exact age"
```

**Step 3 — Apply Generated Specification**
```
/opsx:apply
```

---

## ▶️ Running the Application

**Step 1:** Open your terminal and navigate to the project folder.

**Step 2:** Run the application:
```bash
python app.py
```

---

## 💻 Example Output

```
Age Calculator
Enter your DOB (YYYY-MM-DD): 2004-01-15
Your age is 21 years
```

---

## 🧠 About Spec-Driven Development

**Spec-Driven Development (SDD)** focuses on generating structured implementation plans *before* directly writing code.

OpenSpec helps automate:

- 📋 Requirement planning
- ✅ Task generation
- 🔄 Structured implementation workflows

---

## 🎯 Purpose

This branch demonstrates the implementation of the same application using an **AI-assisted Spec-Driven Development** workflow.

It is intended for comparison with the manually coded implementation available in the **`vibe_coded_submission`** branch.

---

## 👨‍💻 Author

**Kailash Kumar Hedaoo**