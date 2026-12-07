import csv

def text_to_list(to_list, text_content):
    while True:
        line = text_content.readline()
        if not line:
            break
        to_list.append(line.strip())

#Similar to txt to list, but specifically uses split.
#If I used one function for both the csv, and txt, then it makes
#Iterating more difficult
def csv_to_list(to_list, csv_content):
    while True:
        line = csv_content.readline()
        if not line:
            break
        to_list.append(line.strip().split(","))


def display_options(choice_index, choices_list):
    choice_index = int(choice_index)
    print(choices_list[choice_index])


def set_user_answers(choices_list, letters, user_input, user_answers):
    for i in choices_list:
        while user_input not in letters: #answer != a, b, c, d, e
            for j, k in enumerate(i):
                if(j == 0): #index zero holds the choice description
                    print(f"Please choose {k}:")
                    continue
                l = j-1 #The amount of letters is one index shorter than the choice list row
                print(f"{letters[l]}) {i[j]}")

            user_input = input("Enter choice (a-e): ").lower()

        #user_input switches from letter to word: i[index of word]
        match user_input:
            case "a": 
                user_input = i[1]
            case "b":
                user_input = i[2]
            case "c":
                user_input = i[3]
            case "d":
                user_input = i[4]
            case "e":
                user_input = i[5]
            case _:
                user_input = "Issue with user_input"

        user_answers.append(user_input)
        user_input = ""


def main():
    story_file_name = "the_story_file.txt"
    choices_file_name = "the_choices_file.csv"
    story_list = []
    letters = ["a", "b", "c", "d", "e"]
    choices_list = []
    user_answers = []
    user_input = ""

    access_mode = "r"
    story_content = open(story_file_name, access_mode)
    choice_content = open(choices_file_name, access_mode)
    
    text_to_list(story_list, story_content)
    csv_to_list(choices_list, choice_content)

    
    
    print("The Itsy Bitsy Aardvark")

    #Display each choice and retrieve answers
    set_user_answers(choices_list, letters, user_input, user_answers)



    for i in user_answers:
        print(i)

    print()
    reform_story = ""
    for i in story_list:
        #print(i)
        for j in i:
            if(j == "_"):
                continue

            if(j.isnumeric()):
                change_number = int(j)
                #print(j)
                #reform_story.append(user_answers[change_number-1])
                reform_story += user_answers[change_number-1]
                continue
            #print(j)
            #reform_story.append(j)
            if(j.isupper()):#This is just one way to make the story format as lines. Originally I intended on doing if(j == "."), but one of the lines doesn't have  ".", fortunately they all start with a capitalized letter!
                reform_story += f"\n{j}"
                continue
            reform_story += j

    print(reform_story)
    #for i in reform_story:
        #print(i)
                


    #Come back to this later
    '''
    options_unorganized_list = []
    for i in story_list:
        #print(i)
        for j in i:
            if(j.isnumeric()):
                #display_options(j, choices_list)
                #print(j)
                options_unorganized_list.append(int(j))

    #options_unorganized_list = list(dict.fromkeys(options_unorganized_list))

    for i in options_unorganized_list:
        print(i)
    '''
    



main()



'''
Notes
--the story file--
The itsy bitsy _1_ _2_ up the _3_ spout.
Down came the rain and _4_ the _1_ out.
Out came the _5_ and _6_ up all the rain
So the itsy bitsy _1_ went _7_ insane.

The numbers determine the index of the following choices:

--the choices file--
1 an animal name,aardvark,hippo,duck,pelican,t-rex
2 an action word ending in 'ed',jumped,flipped,looked,added,squashed
3 an adjective,impressive,slimy,silly,frozen,magical
4 another action word ending in 'ed',exploded,scattered,flapped,snooped,poked
5 a noun,president,pastry chef,karate,beer mug,tank
6 another action word ending in 'ed',messed,smacked,tripped,danced,slurped
7 an adverb,dreadfully,happily,stupidly,awkwardly,beautifully


Index zero has the definition of the choices that follow, so accounting for index 0 should be easy.

I need to read a line, find each number in the line, then give the user a prompt for the number's description.
I'll also need to remove each "_"

The instructions as I understand them, only intends there to be one choice per number.
Which means a single choice will be re-used for a repeating number.

'''