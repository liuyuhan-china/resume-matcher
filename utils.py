def parse_skills(text):
    text = text.lower()
    text = text.replace(",", " ")
    text = text.replace("，", " ")
    text = text.replace("/", " ")
    text = text.replace("、", " ")

    skills = text.split()


    unique_skills=[]
    for skill in skills:
        if skill not in unique_skills:
            unique_skills.append(skill)

    return unique_skills
