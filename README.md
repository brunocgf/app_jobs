# Search and Apply for Jobs Tool

This is an AI multi-agent job search tool.

The tasks this agent will do are:
- Look for jobs based on predefined descriptions
- Improve existing CV and Resumes based on job descriptions
- Create a Cover Letter based on current CV and job descriptions.

## Data layout

- `prompts/`: system prompts for the agents (`shared.md`, `cv_tailor.md`, `cover_letter.md`)
- `data/input/cv/`: your current CV(s), as Markdown
- `data/input/job_descriptions/`: target job descriptions, one `.md` file per job
- `data/output/tailored_cvs/`: CVs tailored to each job
- `data/output/cover_letters/`: generated cover letters

Files in `data/input/` and `data/output/` are git-ignored because they hold personal data. Only the empty folders are tracked.