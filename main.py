#Loding json file with file handling and Exception Handling.
import json
from processor import valid_candidate
from processor import skill_normalize
from processor import compare_skills
from processor import output_result

try:
    with open("Candidate Processor/data/candidate.json","r") as file:
        candidate = json.load(file)

    #Validate candidate.
    if not valid_candidate(candidate):
        print("Not a valid candidate")
        exit()

    #Normalize The Skills for comparisiion.
    candidate["skills"] = skill_normalize(candidate["skills"])

    #custom job requirements.
    job_requirements = ["python","sql","data analysis","java","pandas","numpy","visualization"]

    #comparing skills
    results = compare_skills(candidate["skills"],job_requirements)
    matched_skills ,unmatched_skills ,percentage_match = results

    #dumping results into a json file.
    output_result(candidate["name"],matched_skills,unmatched_skills,percentage_match)

except FileNotFoundError:
    print("No such file found in directory.")
except json.JSONDecodeError:
    print("Not Valid json Syntax")


