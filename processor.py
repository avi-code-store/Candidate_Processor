# Validaton candidate:
def valid_candidate(candidate):
    #check names.
    if not isinstance(candidate.get("name"),str) or not candidate["name"].strip():
        print("Missing or Invalid name type")
        return False

    #check Email.
    if not isinstance(candidate.get("email"),str) or not candidate["email"].strip():
            print("Missing or Invalid email type")
            return False

    #checking Skills.
    if not isinstance(candidate.get("skills"),list) or len(candidate["skills"]) == 0:
            print("Missing or Invalidname type")
            return False
    for skill in candidate["skills"]:
          if(not isinstance(skill,str)):
                print("Skills ", skill, " is not a valid format")
                return False

    #checking Experience.
    if not type(candidate["experience"]) is int or candidate["experience"] < 0:
          print("Not valid format or negative experience mentioned")
          return False

    return True

# Normalize Skill function:
def skill_normalize(list_skill):
    normalized = []
    for skill in list_skill:
        if skill.strip() == "":continue
        else:normalized.append(skill.strip().lower())
    return normalized      

# Comparing skill with requirement.
def compare_skills(candidate_skills,job_requirements):
    candidate_skill_set = set(candidate_skills)
    job_requirement_set = set(job_requirements)

    #Matched skills of candidate.
    matched_skills = candidate_skill_set & job_requirement_set
    

    #unamtched skills of candidate.
    unmatched_skills = job_requirement_set - candidate_skill_set
    
    #Handling zero job requirements.
    if len(job_requirement_set) == 0:
        print("Job have no requirements")
        return False
    
    #Percentage of skills matched to job requirements.
    matched_percentage = len(matched_skills)/len(job_requirement_set) * 100

    matched_skills = sorted(matched_skills)
    unmatched_skills = sorted(unmatched_skills)
    matched_percentage = round(matched_percentage,2)

    return matched_skills,unmatched_skills,matched_percentage

#Saving result into json file.
import json
def output_result(candidate_name,matched_skills, unmatched_skills, percentage_matched):
    result = {
        "candidate_name" : candidate_name,
        "candidate_matched_skills" :  matched_skills,
        "candidate_unmatched_skills" : unmatched_skills,
        "candidate_matched_perc." : percentage_matched
    }

    #creating a new file and dumping datda into it.
    with open("Candidate Processor/output/result.json","w") as file:
        json.dump(result,file,indent=4)
