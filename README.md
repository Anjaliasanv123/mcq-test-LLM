# MCQ Test with LLM

Enter a topic and get a multiple choice test with score and explanations.

## How it works
1. Gemini generates questions for the topic as structured JSON
2. A Pydantic schema defines the format; invalid questions are dropped
3. ipywidgets shows the options and calculates the score

## Tech stack
Python, Google Colab, Gemini API, Pydantic, ipywidgets

## How to run
Add `GEMINI_API_KEY` in Colab Secrets, run the cells in order,
type a topic and submit your answers.

## Limitations
- The LLM can mark a wrong answer as correct, so answers need checking
- No saved history of scores

#Output

<img width="776" height="389" alt="Screenshot 2026-12-23 151553" src="https://github.com/user-attachments/assets/d7ea9306-6ea2-48ed-b01c-e5df97d82692" />
