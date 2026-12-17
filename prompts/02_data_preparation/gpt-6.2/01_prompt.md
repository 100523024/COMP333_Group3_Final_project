# Actual user prompt — GPT-6.2, 2026-12-16 (Toronto)

Attachments: COMP333_Group3_Final_project-main.zip and comp333-course-project.pdf.

I need to do this project for a class with my team, I am person 2 so I need you to complete the tasks of person 2 and explain them to me. Here is the github of our project so far and the project description : 

Person 1: Start from the raw project dataset. Use an LLM to plan how to combine the relevant data sources into one match-level dataset. Check its recommendations, document the integration steps and decisions, and save the prompts and responses. Make sure each row represents the intended match and that team names, dates, and join results are checked.

Person 2: Use an LLM to help clean the integrated data, transform features, and select features. Check for missing values, duplicates, inconsistent values, and target leakage. Save prompts and responses, document which suggestions were accepted or changed, and coordinate with Person 3 to evaluate the effect of each preparation step.

Person 3: Build a baseline model on the collected dataset before data preparation. Then retrain after cleaning, transformation, and feature selection. Use the team’s chosen metric consistently—F1 for classification, specifying macro or weighted F1 for the three outcome classes—and record the baseline score, each new score, and the difference.

Person 4: Help compare recommendations from two LLMs at each pipeline stage, saving prompts and responses. Ask an LLM to predict outcomes directly on the same held-out test set and compare its results with the trained model using the same metric. Lead the verification process, including checking whether the LLM already knew the dataset. Document the checks and findings.

Person 5: Prepare and present the topic, prediction task, dataset, two LLMs, and pipeline overview. Coordinate with the technical owners so the slides accurately describe their work. Review the final slides and rehearse the presentation.

Person 6: improvement table, model comparisons, direct LLM prediction results, verification process, and lessons learned. Coordinate assembly of the final Colab notebook, public GitHub repository, and PDF slides. Check that the required files and links are included.
