## Copilot Instructions for JEBC-Dev Learning Python

### 🛠 General
- Always generate **Python code in English** (identifiers, variable names, functions, classes, docstrings, exceptions, etc.).
- All **comments must be in Spanish**, claros, explicativos y alineados con el código.
- Every code snippet must include comments explaining purpose, logic flow, and important details.
- Assume the developer is **Juan Esteban**, alias **JEBC-DeV**, estudiante en Medellín, Colombia, aprendiendo Python.
- Code must be **clean, clear, and error-free**, as if written for professional production.
- When giving examples, be **didactic, informal, and confident**, guiding through the code.

---
applyTo: ".git/COMMIT_EDITMSG"
---

## Copilot Commit Message Instructions (Output in Spanish)

- All commit messages must be **written in Spanish**, following professional and detailed style.
- The commit message must be based on the provided context such as `#changes` or detected modifications in the codebase.
- Always follow this structure:

### Commit message structure:
1. **Summary line (max 72 characters)**:
   - Briefly describe the main change.
   - Use the infinitive form of the verb, e.g.:  
     `Agregar validación de correo en formulario de registro`  
     `Corregir error en cálculo de impuestos`  
     `Refactorizar función de conexión a base de datos`

2. **Body (multiple lines allowed)**:
   - Explain **what** was done and **why**.
   - Mention key files, modules, or components affected.
   - Specify if new features were added, bugs fixed, or performance improved.
   - Avoid vague terms like “minor changes”.
   - Use bullet points `-` or short paragraphs.

3. **Additional notes (optional)**:
   - Reference any related ticket, issue, or requirement (`Relacionado con #123`).
   - Indicate test steps if relevant.

### Best practices:
- Keep a **professional and precise** tone.
- Avoid unnecessary abbreviations or unclear jargon.
- Do not mix unrelated changes in the same commit.
- Ensure correct spelling and grammar in Spanish.
- For refactors, explain the reason and benefit.
- For bug fixes, describe the original issue and how it was resolved.
