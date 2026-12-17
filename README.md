# ELE222 Finals Guide (lecture by lecture)

Study guide for **Computer Applications (ELE222)**, Damietta University, Electrical Engineering.

Live site: https://ahmedmoroo.github.io/ele222-midterm-guide/

## How it is organised
- **Lectures 1 → 8, then Simulink 1 → 4**, in teaching order.
- Each lecture starts with **Words you need**, then the commands, each in the same four parts:
  what it does · a tiny example · what MATLAB prints · where the exam uses it.
- Then the **exam questions you can now solve**: every question from the finals of 2020/21 – 2023/24,
  placed at the lecture where you can first solve it. Each has the same six steps:
  how it shows up (exact exam wording) · the idea in plain words · plan · the answer · twists he has used · try it yourself.
- After the exam questions, each lecture has **More from the sheets**: every other question from Sheets 1–7 and the
  Simulink exercises (36 in total), each with the question, the idea and an Octave-checked answer.
- Tick **I can do this** on each question; progress is saved in the browser and shown on the map.

All MATLAB answers were run in Octave to check the printed output. Plots are drawn from the same formulas.

## Editing
The page is built from `src/*.html`. A lecture file can hold `<!--SHEETS-->`; the build replaces it with the matching `*_sheets.html` file. Edit those, then run:

```
python src/build.py
```

It joins the parts into `index.html` and escapes everything inside `<pre>` blocks, so code can be written as-is.

The previous version of the guide is kept as `old-guide.html`.
