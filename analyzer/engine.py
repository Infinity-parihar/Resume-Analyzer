import email
import re

TECH_SKILLS_DB = {
    "python", "django", "flask", "fastapi", "javascript", "react", "vue", "angular",
"nodejs", "express", "sql", "postgresql", "mysql", "mongodb", "sqlite", "redis",
    "aws", "azure", "docker", "kubernetes", "git", "github", "gitlab", "cicd", "devops",
    "html", "css", "tailwind", "bootstrap", "rest api", "graphql", "typescript",
    "java", "spring boot", "c++", "c#", "dotnet", "php", "laravel", "ruby", "rails",
    "machine learning", "deep learning", "nlp", "pandas", "numpy", "scikit-learn"
}

def analyze_resume(resume_text,jd):
    resume_lower= resume_text.lower()
    jd_lower = jd.lower()


    ''' Contact Info 15% weightage '''
    has_mail = bool(re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text))
    has_phone = bool(re.search(r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b', resume_text))

    contact_score = 0
    if has_phone: contact_score += 50
    if has_mail: contact_score += 50

    '''Heading cheching 20 weightage'''

    sections = {
        "experience": ["experience", "work history", "employment history", "professional experience"],
        "education": ["education", "academic background"],
        "skills": ["skills", "technical skills", "technologies", "core competencies"],
        "projects": ["projects", "personal projects", "academic projects"]
    }

    section_present=[]
    section_missing=[]
    section_score=0

    for key, val in sections.items():
        found=False
        for i in val:
            if re.search(r'\b'+re.escape(i)+ r'\b',resume_lower):
                found=True
                break
        if found:
            section_present.append(key.capitalize())
            section_score+=25
        else:
            section_missing.append(key.capitalize())

    jd_skills = set()
    for skill in TECH_SKILLS_DB:
        if re.search(r'\b'+re.escape(skill) +r'\b',jd_lower):
            jd_skills.add(skill)

    #if jd_skills are empty coz of no skills req in jd
    if not jd_skills:
        words = re.findall(r'\b[a-zA-Z]{3,}\b', jd_lower)
        #excluding common words
        stopwords = {"with", "this", "that", "from", "have", "development",
                "developer", "engineer", "software", "work", "team"}
        jd_skills ={w for w in  words if w not in stopwords}

    matching_skills=[]
    missing_skills=[]

    for skill in jd_skills:
        if re.search(r'\b' + re.escape(skill) + r'\b', resume_lower):
            matching_skills.append(skill)
        else:
            missing_skills.append(skill)

    
    if jd_skills:
        skills_score = (len(matching_skills)/(len(jd_skills)))*100
    else :
        skills_score=100


    ''' Checking length of resume '''
    word_count=len(resume_text.split())
    format_score= 100
    tips=[]

    if word_count<150:
        format_score-=40
        tips.append('Your resume is too short, add more detail')

    elif word_count>1000:
        format_score-=20
        tips.append('Your esume is too large')

    if not has_mail:
        tips.append('Add your email ID')
    if not has_phone:
        tips.append('Add phone number')

    for i in section_missing:
        tips.append(f'Add section {i} into your resume')

    for i in missing_skills:
        tips.append(f'Add the keyword {i} if you have the skill')

    final_score= round(
        skills_score*0.5 + section_score*0.2 +contact_score*0.15 +format_score*0.15 
    )

    return {
        'score':final_score,
        'metrices':{
            'skill_match':round(skills_score),
            'sections': section_score,
            'contact': contact_score,
            'formatting': format_score
        },
        'skills' :{
            'found':matching_skills,
            'missing': missing_skills
        },
        'sections':{
            'found': section_present,
            'missing': section_missing
        },
        'word_count' : word_count,
        'tips': tips
    }
    

    
    



