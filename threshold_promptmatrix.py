from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent
data_folder = project_folder / "data"
threshold_folder = data_folder / "threshold"

threshold_folder.mkdir(parents=True, exist_ok=True)

System_prompt = (
    "You are a screenplay writer. Write an original English screenplay dialogue scene of approximately 1-2 page. Follow the requested "
    "screenplay format carefully. The scene must contain atleast 350 words and should not exceed 600 words. "
    "The scene should be developed within 18-25 dialogue turns. Do not provide any introduction, title, explanation, or summary outside the scene. "
    "Include exactly two characters. Develop the conversation fully before bringing the scene to an end. Do not leave any character's dialogue unfinished. "
)

#threshold prompt matrix

threshold_prompt_data = [
    {
        "Prompt_ID": "TR001",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Crime thriller",
        "Dialogue_Function":  "Interrogation",
        "Setting": "Motel room",
        "Character_Count" : 2,
        "Character_A" : "Maurice, a detective",
        "Character_B" : "Sally, a witness",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Maurice is investigating multiple car robberies that took place by the dock. He checked the CCTV footage and saw an old man Sally "
            "working by the dock at the same hour the cars were stolen. Surprisingly Sally hasn't come in to work after the night of robbery that makes him a prime suspect. "
            "After doing some thorough investigation Maurice found that sally is living in a motel room right outside the city. So, he went over to confront him. The conversation "
            "should end with Sally saying he witnessed the crime but he was threatened by the robbers and so he has been living in the motel room for the fear of life. "
        )
    },
    {
        "Prompt_ID": "TR002",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Family Drama",
        "Dialogue_Function":  "Revelation",
        "Setting": "Hospital",
        "Character_Count" : 2,
        "Character_A" : "Nancy, an elder sister",
        "Character_B" : "Maya, a younger sister",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Nancy and Maya have been waiting in the hospital waiting area waiting for the doctor to come outside with news about their dad. Their dad has parkinson disease. "
            "Maya has been taking care for their father as a carer while Nancy went away to the capital 5 years ago following a career dispute with her dad. She didn't come home even once in those 5 years. "
            "Upon hearing about her father's news Nancy rushed to the hospital where she saw maya who was very upset with her for abandoning her when she needed her elder sister the most. Their conversation "
            "should end with Maya discovering the actual reason of Nancy going away from home 5 years ago. "
        )
    },
    {
        "Prompt_ID": "TR003",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Action",
        "Dialogue_Function": "Warning",
        "Setting": "Ferry terminal",
        "Character_Count" : 2,
        "Character_A" : "Brad, a security officer",
        "Character_B" : "Mark, a courier",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Mark was completing the delievery job for a high potential client. He was waiting for the ferry when the security officer, Brad stopped him and started questioning about the parcel. "
            "To answer his questions Mark said he was only the delivery guy and knew nothing about the parcel. Brad then confirmed he got a call about stolen things in that box and he was asked to "
            "make sure Mark doesn't board the ferry with that package. The conversation should end with Mark tryin to convince Brad to let him go as he might lose his job if he did not complete this delivery. "
        )
    },
    {
        "Prompt_ID": "TR004",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Action",
        "Dialogue_Function": "Dilemma",
        "Setting": "Research lab",
        "Character_Count" : 2,
        "Character_A" : "Pete, a scientist",
        "Character_B" : "Buck, a system commander",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Pete and Buck was working on an experiment when Buck noticed that their equipment malfunctioned and there was a gas leakage. Their whole life's work was in that lab. In order for the leakge to stop "
            "Buck has to make a very difficult call that may involve burning down the entire lab and that would mean they will lose all their life's work. But if they don't make that decision immediately the radiation from the "
            "gas leakage could cost them their lives. Their conversation should end with Pete not letting Buck to destroy the equipment as believes he can't recover from the loss of losing all his experiments done in that lab. "
        )
    },
    {
        "Prompt_ID": "TR005",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Romance",
        "Dialogue_Function": "Confession",
        "Setting": "Flower shop",
        "Character_Count" : 2,
        "Character_A" : "Lily, a florist",
        "Character_B" : "Pauly, her regular customer",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Lily works at a flower shop and every morning Pauly drops in at her shop to buy lillies on his way to the work. He has been doing this for almost 6 months now. Its almost like Lily knew at this point even if nobody "
            "else visits her shop pauly will drop in every morning to buy lillies. She never asked what he does with fresh flowers everyday. Its almost as if she knew he was there for her and not the flowers. One day, Lily told "
            "Pauly she is moving out of the city to go live with her mum as she can't afford her rent anymore. Their conversation should end with Pauly finally confessing his feeling to Lily and trying to convince her to stay back. "
        )
    },
    {
        "Prompt_ID": "TR006",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Thriller",
        "Dialogue_Function": "Negotiation",
        "Setting": "warehouse",
        "Character_Count" : 2,
        "Character_A" : "William, a detective",
        "Character_B" : "Victor, a smuggler",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "William arranges a secret meeting with Victor to gather information about this huge smuggling operation that he is currently investigating. But victor is only willing to give up all the informations he know about that "
            "secret smuggling operation in exchange of witness protection. Now william cannot guarantee witness protection to Victor but he is trying to negotiate a different reward for him for example, undoing all his parking tickets in "
            "the system and things like that. Their conversation should end with Victor agreeing to give him information about the big smuggling operation without witness protection. "
        )
    },
    {
        "Prompt_ID": "TR007",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Drama",
        "Dialogue_Function": "Apology",
        "Setting": "Theatre backstage",
        "Character_Count" : 2,
        "Character_A" : "Steve, a film director",
        "Character_B" : "Bella, an actress",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Bella is a brilliant actress but Steve has a short temper. Often he loses his calm infront of everyone if things doesn't go his ways. One day Steve shouted at Bella infront of all the crew members that too in the middle of the shooting "
            "as Bella had to do multiple take to perfect one particular scene. Bella found this utterly humiliating. After the film shooting was over, Bella decides to leave the production house and go with another studio. Upon learning this Steve "
            "tries to convince Bella to stay back. Their conversation shoould end with Steve apologizing to Bella for his behaviors and promise to watch his words in the future. "
        )
    },
    {
        "Prompt_ID": "TR008",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Science fiction",
        "Dialogue_Function": "Suspicion",
        "Setting": "Science fair",
        "Character_Count" : 2,
        "Character_A" : "Nowmy, a phd student",
        "Character_B" : "Bobby, a researcher",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Nowmy and Bobby was working on a project together for an upcoming science fair. They have been getting along really well since the begnning of the project. But on the final day of the science fair when it was time to present their "
            "project to thei supervisor Bobby discovers that all their data was missing from the laptop. Bobby looks at Nowmy with suspicious eyes as she was the only other person who had access to his laptop. After their supervisor left Bobby "
            "started accusing Nowmy for the mishap. Their conversation should end with both of them discovering that neither of them was responsible for the mishap rather an antivirus was involved. "
        )
    },
    {
        "Prompt_ID": "TR009",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Family drama",
        "Dialogue_Function": "Disagreement",
        "Setting": "Backyard",
        "Character_Count" : 2,
        "Character_A" : "Scott, a father",
        "Character_B" : "Jack, a son",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Jack got a new job that would mean he has to move overseas. As he is the only kid, Scott always wanted his son to look after family business after his graduation. But Jack never agreed with this as he wanted to build his own identity. "
            "Upon learning about Jack's new job opportunity Scott tried to hold him back but Jack did not agree with his father and laready made up his mind of going away. Their conversation should end with Scott trying really hard to convince his "
            "son but Jack has already confirmed the job and booked his flight tickets. "
        )
    },
        {
        "Prompt_ID": "TR010",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Thriller",
        "Dialogue_Function": "Fear",
        "Setting": "Hotel reception",
        "Character_Count" : 2,
        "Character_A" : "Natalie, a guest",
        "Character_B" : "Adam, hotel manager",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "It was late at night when Natalie ran to the hotel reception sweating.  When the hotel manager, Adam asked her if everything is okay with her, she told him someone was repeatedly knocking at her door and when she opened the door she "
            "saw no one outside. At first Adam thought some kid was playing the prank but to reassure Natalie further he checked the hotel's CCTV footage when he discovered something very strange. Their conversation should end with Adam sharing with "
            "Natalie what he saw in the security camera and he suspects someone dangerous might have break in to the hotel. "
        )
    },

]

#converting the threshold prompts into a dataframe

threshold_prompt_df = pd.DataFrame(threshold_prompt_data)

#validation checks

if threshold_prompt_df["Prompt_ID"].duplicated().any():
    raise ValueError("Each threshold Prompt_ID must be unique.")

if threshold_prompt_df["Prompt_Text"].isna().any():
    raise ValueError("Prompt_Text cannot contain missing values")

if not(threshold_prompt_df["Prompt_Type"] == "Dialogue").all():
    raise ValueError("All prompts must be dialogue prompts only.")
    

#displaying some random columns from the prompt matrix 
if __name__ == "__main__":

    print("\nThreshold Prompt matrix:")
    print(
        threshold_prompt_df[
            [
                "Prompt_ID",
                "Prompt_Type",
                "Genre",
                "Dialogue_Function",
                "Setting",
                "Character_Count",
                "Target_Words"
            ]
        ].to_string(index=False)
    )


#CSV export

output_file = threshold_folder / "threshold_prompt_matrix.csv"
threshold_prompt_df.to_csv(output_file,index=False,encoding="utf-8")

