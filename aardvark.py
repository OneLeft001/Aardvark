import csv

def text_to_list(to_list, text_content):
    while True:
        line = text_content.readline()
        if not line:
            break
        to_list.append(line.strip())


def main():
    story_file_name = "the_story_file.txt"
    choices_file_name = "the_choices_file.csv"
    story_list = []

    access_mode = "r"
    text_content = open(story_file_name, access_mode)
    #print(text_content.read())
    text_to_list(story_list, text_content)
    for i in story_list:
        print(i)
    print("The Itsy Bitsy Aardvark")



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