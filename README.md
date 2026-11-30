# Resume Matcher

A Python command-line tool that compares your resume to a job posting and shows your match percentage and the skills you're missing.

## The Problem
Students applying to internships tailor their resumes for every posting but have no quick way to see which skills a job asks for that their resume is missing. Resume Matcher compares a resume to a job posting and shows a match percentage and the missing skills, so students can fix real gaps before applicant tracking systems filter them out.

## How It Works
1. The program reads a resume and a job posting from two plain text files (the sample files by default, or any two paths you pass in).
2. If either file is missing, empty, a folder, or not plain text, it prints an error and stops.
3. Both texts are lowercased and punctuation is stripped (keeping characters like `+`, `#`, and `.` so skills like `c++`, `c#`, and `node.js` still match).
4. Each text is checked against a built-in list of 45 common tech skills. Skills are matched as whole words, so `java` doesn't count inside `javascript`. Common alternate spellings count too, so `JS` matches `javascript` and `k8s` matches `kubernetes`.
5. Skills in the posting are split into ones the resume has and ones it's missing.
6. Match % = matched skills ÷ posting skills × 100, then a report is printed with the missing skills grouped by category (languages, frameworks & libraries, tools & platforms, databases, concepts, soft skills).

![System Diagram](docs/system_diagram.png)

Planning: [Eisenhower Matrix](docs/eisenhower_matrix.pdf)

## Tech Stack
- **Language:** Python 3 (tested on 3.9+)
- **Libraries:** Python standard library only (`os`, `sys`); nothing to install with pip
- **External tools:** None
- **Data storage:** Plain text files for the resume and posting; the skill list is stored in `matcher.py`

## Setup and Usage
1. Make sure Python 3 is installed:
   ```bash
   python3 --version
   ```
2. Clone the repo and move into it:
   ```bash
   git clone https://github.com/havishs9/resume-matcher.git
   cd resume-matcher
   ```
3. Run it on the included sample files:
   ```bash
   python3 matcher.py
   ```
4. Run it on your own files (save your resume and the posting as `.txt` files first):
   ```bash
   python3 matcher.py path/to/resume.txt path/to/posting.txt
   ```

### Example
Input: [`samples/resume.txt`](samples/resume.txt) and [`samples/posting.txt`](samples/posting.txt). The posting asks for things like:
```
- Build backend services in Java and Spring Boot
- Write SQL queries against PostgreSQL databases
- Deploy services with Docker on AWS
- Bonus: experience with JS, React.js, or k8s
```

Output of `python3 matcher.py`:
```
==============================
        RESUME MATCHER
==============================
Match: 65%

Skills you have (11):
  + python
  + java
  + javascript
  + c++
  + sql
  + git
  + linux
  + react
  + postgresql
  + data structures
  + algorithms

Skills you're missing (6):
  Tools & platforms:
    - docker
    - kubernetes
    - aws
  Frameworks & libraries:
    - spring boot
  Soft skills:
    - communication
    - teamwork
```

### Error handling examples
```
$ python3 matcher.py missing.txt samples/posting.txt
Error: could not find missing.txt

$ python3 matcher.py resume.pdf samples/posting.txt
Error: resume.pdf is not a plain text file (.txt)

$ python3 matcher.py samples/resume.txt
Usage: python3 matcher.py [resume.txt posting.txt]
```

## Roadmap
### MVP (v1.0)
- [x] Read the resume and job posting from text files
- [x] Built-in list of common tech skills
- [x] Case-insensitive, whole-word skill matching
- [x] Find skills in the posting that are missing from the resume
- [x] Calculate and print a match percentage
- [x] Clear error messages for missing, empty, or non-text files
- [x] Pass file paths as command-line arguments

### Features
- [x] Synonym handling (e.g., "JS" matches "JavaScript", "k8s" matches "Kubernetes")
- [x] Group missing skills by category (languages, frameworks, tools, databases, concepts, soft skills)

### Future (v2.0+)
- [ ] Custom keyword list loaded from a separate file
- [ ] Compare one resume against several postings and rank them
- [ ] Save results to a report file
- [ ] Application tracker that saves company, role, deadline, status, and match score

## Demo
Video walkthrough:
(https://youtu.be/BX8OBtFZBr8)
