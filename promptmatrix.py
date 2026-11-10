from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent

data_folder = project_folder / "data"
data_folder.mkdir(exist_ok=True)
    

System_prompt = (
    "You are a screenplay writer. Write an original English screenplay dialogue scene of approximately 1-2 page. Follow the requested "
    "screenplay format carefully. The scene must contain atleast 350 words and should not exceed 600 words. "
    "The scene should be developed within 18-25 dialogue turns. Do not provide any introduction, title, explanation, or summary outside the scene. "
    "Include exactly two characters. Develop the conversation fully before bringing the scene to an end. Do not leave any character's dialogue unfinished. "
    
)
#fixed variables are : prompt_type, language, character count, screenplay format and target words
#changing variables are : genre, dialogue function, setting, character A and B
prompt_data = [
    {
        "Prompt_ID": "PR001",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Crime thriller",
        "Dialogue_Function":  "Confrontation",
        "Setting": "airport",
        "Character_Count" : 2,
        "Character_A" : "Bruce, a detective",
        "Character_B" : "Jimmy, a serial killer",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Bruce has been looking for Jimmy for 7 years as Jimmy is wanted for 3 murders. "
            "Jimmy has moved across 5 countries and changed his looks to avoid being recognised. "
            "Bruce finally caught Jimmy in Miami airport while he was trying to flee the country. "
            "Jimmy tried to run away but failed.Their conversation should sound really intense and end with Jimmy "
            "discovering something unexpected"
        )
    },
    {
        "Prompt_ID": "PR002",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Family Drama",
        "Dialogue_Function":  "Conflict",
        "Setting": "Kitchen",
        "Character_Count" : 2,
        "Character_A" : "Sarah, a daughter",
        "Character_B" : "Mila, a mother",
        "Target_Words" : "350-600",
        "Prompt_Text" :(
            "Sarah sneaked out of her window late at night to go to a party "
            "Mila found out she was not in her bedroom. Sarah returned home "
            "late at night and found her mother waiting for her in the kitchen "
            "Both started shouting at each other. Sarah felt Mila does not respect her boundaries "
            "Their conversation become emotional but still remain unresolved at the end "
            )

    },
    {
        "Prompt_ID": "PR003",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Action",
        "Dialogue_Function": "Dispute",
        "Setting": "Rooftop",
        "Character_Count" : 2,
        "Character_A" : "James, a spy",
        "Character_B" : "John, a bodyguard",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "James was caught by John taking pictures of the President while he was in a meeting. "
            "John was angry as the pictures were highly confidential and had fatal consequences if "
            "they got leaked. John started chasing James and demanded the camera from him "
            "James was no ordinary spy, he climbed up to the rooftop and jumped to another building "
            "Their conversation should sound tensed and fast-paced and end with James escaping John. "
        )

    },
    {
        "Prompt_ID": "PR004",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Science Fiction",
        "Dialogue_Function": "Disagreement",
        "Setting": "Spaceship",
        "Character_Count" : 2,
        "Character_A" : "Robert, an astraunaut",
        "Character_B" : "Peter, an engineer",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Robert dreamt of going into space eversince he was a little kid. His bestfriend Peter built a spaceship that "
            "can make a round trip to Mars theoretically. Robert got selected for the mission and if succcesful he "
            "will be the first person to step foot on Mars. Robert and Peter began their journey and midway through the journey "
            "Peter realised they don't have enough fuel to go any further and must return back to earth immediately. But Robert is "
            "unwilling to return back. Their conversation should end in disagreement where peter want to return back to earth to save both their lives but Robert "
            "wishes to continue in this journey to fulfill his lifelong dream. "
        )

    },
    {
        
        "Prompt_ID": "PR005",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Romance",
        "Dialogue_Function": "Confession",
        "Setting": "Beach",
        "Character_Count" : 2,
        "Character_A" : "Monica",
        "Character_B" : "Brandon",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Brandon lives next door to Monica since they were little kids. They pratically grew up together. Monica always saw Brandon as a bestfriend but "
            "Monica was always more than a friend to him. Brandon never said anything as he was too afraid ruin their friendship Their families booked a holiday "
            "to Bali to spend the summer together. While on vacation Monica met a local guy and started going out with him. Brandon was really hurt when he saw this. "
            "So he decided to confess about his feelings to Monica. Their conversation should end with Monica acting absolutely shocked as she never thought of Brandon "
            "as more than a friend. "
    
        )

    },
    {
        "Prompt_ID": "PR006",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Thriller",
        "Dialogue_Function": "negotiation",
        "Setting": "Bank",
        "Character_Count" : 2,
        "Character_A" : "Brad, a robber",
        "Character_B" : "Mike, a bank manager",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Brad is a dangerous criminial who is wanted for 2 major robberies. This time he planned to go even bigger. He is planning to rob a bank. On the day of "
            "the robbery Brad along with his 5 accomplices entered the bank in disguise. When the bank manager, Mike tried to stop him Brad took 3 hostages to gain some leverage "
            "Mike calmed down when Brad asked him to open the vault as Mike is the only one to know the passcode to that vault. Mike pressed the silent alarm without anyone realising "
            "So, Mike started negotiating with Brad to kill some time. The conversation should end with Brad failing to rob the vault as the police car arrives.  "
           
    
        )

    },
    {
        "Prompt_ID": "PR007",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Drama",
        "Dialogue_Function": "disagreement",
        "Setting": "Living room",
        "Character_Count" : 2,
        "Character_A" : "Mary, a failed actress",
        "Character_B" : "Natasha, a costume designer",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Mary recently moved in with Natasha while she is trying to pursue her dream of being an actress. Mary stays home most of the time while natasha is always travelling "
            "due to work. They both came into an arrangement where natasha pays her half of the rent to Mary and she is responsible to hand that over to the landlord along  "
            "with her half of the rent. One morning Natasha came back from a work trip and found a eviction notice from her landlord. Turns out Mary hasn't been paying rent for the last 3 months. "
            "Instead she has been using that money to support her luxurious lifestyle as she earns nothing from being a failed actress. Their conversation should end with Natasha getting super upset "
            "on Mary when she finds out the truth about her. "
           
        )

    },

    {
        "Prompt_ID": "PR008",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Action",
        "Dialogue_Function": "misunderstanding",
        "Setting": "Garage",
        "Character_Count" : 2,
        "Character_A" : "Cooper, a personal investigator",
        "Character_B" : "Graham, a corporate man ",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Cooper has been hired by Graham's stepdad as he believes Graham is involved in money laundering and is stealing from his company. Cooper has been tracking  "
            "every move of Graham for months now. Graham finally realises someone is following him and one day he caught cooper red handed when he was outside his house "
            "spying with a binocular. Graham thought cooper was some pervert trying to sneek peek a view of his wife. Graham started beating cooper up while he was trying "
            "to clarify his actual reason of being there. The conversation should end with graham finding out about his stepdad's concern regarding him. "     
        )

    },

    {
        "Prompt_ID": "PR009",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Science Fiction",
        "Dialogue_Function": "Breakthrough",
        "Setting": "Lab",
        "Character_Count" : 2,
        "Character_A" : "Norah, a physicist",
        "Character_B" : "Bob, a scientist",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Norah has been involved in a secret NASA project for a year now. During her tenure she made an unusual discovery of a new planet that has never been discovered "
            "before. She further believes if her calculation is right there might also be living beings on that new planet that the world is still unaware about. She takes her "
            "findings to her boss, Bob. Bob is in utter disbelief because if this is true it would change the entire dynamics of solar system. The conversation should end with "
            "Bob considering to send a team in space to find the truth about Norah's findings. "     
        )

    },

    {
        "Prompt_ID": "PR010",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Drama",
        "Dialogue_Function": "betrayal",
        "Setting": "Restaurant",
        "Character_Count" : 2,
        "Character_A" : "Robert",
        "Character_B" : "Brody",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Robert and Brody are childhood best friends. Robert now works at a coffee shop and Brody works as a bartender. Both of them are really unhappy at their current jobs. "
            "One day they decided to open a restaurant together and be their own boss. Both of them left their current jobs and robert used up all his savings to buy a place for their restaurant. "
            "Brody was broke at that time and agreed to pay him back later. Suddenly, Brody took off and dissapeared without saying anything to robert. Robert had to do everything alone. After 10 years, "
            "Brody suddenly appeared infront of robert wanting a way back in. Their conversation should end with Robert being in absolute disbelief of Brody's audacity. "     
        )

    },
    {
        "Prompt_ID": "PR011",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Romance",
        "Dialogue_Function": "persuasion",
        "Setting": "School campus",
        "Character_Count" : 2,
        "Character_A" : "Mona, a teacher",
        "Character_B" : "David, a fellow colleague",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Mona teaches in a high school in a small village of south western coast of England. David is her co-worker. David is really fond of Mona. David lives alone and Mona was the only reason he "
            "stayed at this low paying job for the last 5 years. He was recently approached by the University of Cambridge to teach physics there. But, David couldn't stand the idea of being so far away "
            "from Mona. So, he applied to Cambridge for Mona without informing her. When Mona got accepted, David thought she will be over the moon but the opposite happened. Mona was born here and her "
            "entire life is in this small village so she will never leave her home. Their conversation should end with David trying his very best to convince Mona to accompany him to Cambridge. "     
        )

    },
    {
        "Prompt_ID": "PR012",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Drama",
        "Dialogue_Function": "Proposal",
        "Setting": "Studio",
        "Character_Count" : 2,
        "Character_A" : "Steven, a musician",
        "Character_B" : "Melvin, a music manager",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Steven's music was ahead of his time. He had a gifted voice. He would perform on the roads in exchange for few bucks. He was hardly getting by and started realising he needs to get a real job. "
            "But all his life he was just waiting for one opportunity. One fine morning Melvin who represents some very talented musicians of the country was passing through him when he realised steven "
            "has a really good voice. Melvin approached Steven and asked him to come to his studio the next morning. The next morning, steven went and melvin proposed to represent him. Their conversation "  
            "should end with steven agreeing to Melvin's proposal of representing him as a musician. " 
        )

    },
    {
        "Prompt_ID": "PR013",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Science Fiction",
        "Dialogue_Function": "Disappointment",
        "Setting": "Cafeteria",
        "Character_Count" : 2,
        "Character_A" : "Chris, a biologist ",
        "Character_B" : "Lloyd, a botanist ",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Chris and Lloyd have been working together for 6 years for their shared love of the plant world. Chris was working with a new species of bug that was recently brought it into his lab "
            "from North Africa. Chris wanted to get Lloyd's opinion and mistakenly left the jar containing the bug in Lloy's greenhouse. Next morning Chris came a bit early only to find out that the  "
            "bug is missing and all the plants in Lloy's greenhouse has been destroyed. Chris has to break this information to Lloyd. Their conversation should end with Lloyd in utter disbelief as "  
            "his entire life's work has been destroyed."
        )

    },
    {
        "Prompt_ID": "PR014",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Thriller",
        "Dialogue_Function": "Shock",
        "Setting": "Birthday party",
        "Character_Count" : 2,
        "Character_A" : "Jasper, a magician ",
        "Character_B" : "Emma, a mother ",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "It was a birthday party of Emma's 5 year old who is obsessed with magic. So, Emma decided to surprise his son with a magician at this birthday party and invited Jasper. One of his magic trick "
            "involved disappearing Emma's son with the help of a satin sheet. While everyone was clapping, Emma realised her son was really missing. She insisted Jasper stops kidding around and bring her  "
            "son back immediately. Jasper started acting strange as if he has bipolar disorder. He pretended he can't remember he disappeared Emma's son. Their conversation should end with Emma absolutely losing "  
            "her mental sanity over her missing son."
        )

    },
    {
        "Prompt_ID": "PR015",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Action",
        "Dialogue_Function": "Blackmail",
        "Setting": "Courthouse",
        "Character_Count" : 2,
        "Character_A" : "Justin, a journalist",
        "Character_B" : "Paul, a lawyer",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Paul is the most successful defense lawyer this town has ever seen. But there has been allegations over his moral codes over the years as he only represents big gangster families. Justin has been "
            "following paul's story for a while now as he wants to write an article about him. In doing so, Justin caught Paul red-handed trying to bribe the judge in the courthouse. He even recorded the whole "
            "conversation on his phone. Justin then started blackmailing paul for informations against his clients in exchange of the recordings. But paul won't give up so easily. Their conversation should end "  
            "with justin trying to run away from paul to save his life along with the evidence. "
        )

    },
    {
        "Prompt_ID": "PR016",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Romance",
        "Dialogue_Function": "Broken Trust",
        "Setting": "Bedroom",
        "Character_Count" : 2,
        "Character_A" : "Anna, mayor's daughter ",
        "Character_B" : "Joe, a con man ",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Joe has been following Anna for weeks learning all about her daily routine. One day he accidentally ran into Anna and spilt her coffee but it was all intentional. Joe offered to take her out on a coffee "
            "suggesting its the least he could do for her. Before they realised they started hanging out everyday. One day Anna invited Joe over to her house. She stepped outside her room to bring him some tea and upon "
            "returning she caught Joe red handed stealing jewels from her cupboard. Their conversation should end with Anna realising Joe intentionally became close with her for her money. "  
        )

    },
    {
        "Prompt_ID": "PR017",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Family Drama",
        "Dialogue_Function": "Disappointment",
        "Setting": "Yard",
        "Character_Count" : 2,
        "Character_A" : "Kenny, a father",
        "Character_B" : "Matthew, a son",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Kenny always wanted Matthew to become a footballer as he couldn't due to a knee injury. But Matthew is not a sport person at all. He is terrible at football. All his life his dad pushed him to take football "
            "lessons. Matthew didn't like how his dad always put pressure on him for a thing he has no interest on. So, he secretly started hanging out with his friends instead of going to his football lessons. Kenny "
            "finds out about this when the coach told him that matthew hasn't come in for a month. Their conversation should end with Kenny being disappointed with his son about he lied to him for a month. "  
        )

    },
    {
        "Prompt_ID": "PR018",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Science Fiction",
        "Dialogue_Function": "Jealousy",
        "Setting": "Time square",
        "Character_Count" : 2,
        "Character_A" : "Perry, a superhero",
        "Character_B" : "Maury, a villain",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "The government is undergoing some secret experiments to create super soldiers to protect the earth. It went both well and horribly wrong. Perry and Maury signed up for this experiment knowing the "
            "consequence. Perry got the superpower of invisibility with almost no change to his physical appearance. Maury's DNA on the other hand reacted negatively to the same experiment turning him into a beast  "
            "Maury couldn't handle it and started attacking Perry out of jealousy. Their conversation should end with perry requesting Maury to stop being so unhinged as he is at no fault for this crrent situation. "  
        )

    },
    {
        "Prompt_ID": "PR019",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Family Drama",
        "Dialogue_Function": "Argument",
        "Setting": "Family dinner",
        "Character_Count" : 2,
        "Character_A" : "Jerry, elder brother",
        "Character_B" : "Christopher, yonger brother",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Christopher has been looking after his dad's business since the last 7 years. Jerry went away right after college and never really kept in touch with his family. Upon hearing about his father's death, "
            "he came back after almost 12 years and claimed his position as a CEO in his dad's company as he is the elder son of the family. Christopher found it extremely unfair as he was away all these years pursuing "
            "his dreams of world travelling while he was the one handling family business all these years. Their conversation should end with Christopher threatening Jerry to stop with his nonsense otherwise he will take "
            "take this to the court. "  
        )

    },
    {
        "Prompt_ID": "PR020",
        "Prompt_Type": "Dialogue",
        "Language": "English",
        "Genre": "Psychological thriller",
        "Dialogue_Function": "Fear",
        "Setting": "Train station",
        "Character_Count" : 2,
        "Character_A" : "Haley, a teenage girl",
        "Character_B" : "Marshall, her stepdad",
        "Target_Words" : "350-600",
        "Prompt_Text" : (
            "Haley had to live with her stepdad after her mom passed away as she has no other family. Marshall is an alcoholic and does not let haley go to school or have any friends and make her do every chore in the house. "
            "He locks her in the house. Haley was once a bright student and dreams of becoming a doctor someday and for that to happen she has to escape her abusive step dad. One day while her dad was passed out in the couch, "
            "she grabbed the house key and drove to the train station. Before she could board any train, Marshall found her but haley stood her ground and decided not to fear him anymore. Their conversation should end with "
            "haley creating a scene at the station when Marshall tries to take her away. "  
        )

    },

]


#now converting the prompt list inta a dataframe
prompt_df = pd.DataFrame(prompt_data)

#Data validation checks

if prompt_df["Prompt_ID"].duplicated().any():
    raise ValueError("Each Prompt_ID must be unique.")

if prompt_df["Prompt_Text"].isna().any():
    raise ValueError("Prompt_Text cannot contain missing values")

if not(prompt_df["Prompt_Type"] == "Dialogue").all():
    raise ValueError("All prompts must be dialogue prompts only.")


#displaying some random columns from the prompt matrix 
if __name__ == "__main__":

    print("\nPrompt matrix:")
    print(
        prompt_df[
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

output_file = data_folder / "prompt_matrix.csv"
prompt_df.to_csv(output_file,index=False,encoding="utf-8")
