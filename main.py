#This is another project from Day 3. The object was to create a game based on user inputs. 

print(r'''

        _______
      .'_/_|_\_'.
      \`\  |  /`/
       `\\ | //'
   jgs   `\|/`
           `

                        '
               '                 '
       '         '      '      '        '
          '        \    '    /       '
              ' .   .-"```"-.  . '
                    \`-._.-`/
         - -  =      \\ | //      =  -  -
                    ' \\|// '
      jgs     . '      \|/     ' .
           .         '  `  '         .
        .          /    .    \           .
                 .      .      .
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
question1 = input("Do you want to go left or right? :\n").lower()

# question3 = input("Which door do you choose? Red, yellow, or blue? :")

if question1 == "left":
    # print("Onward.")
    question2 = input("Do you want to swim or wait? :\n").lower()
    if question2 == "wait":
        question3 = input("Which door do you choose? Red, yellow, or blue? :\n").lower()
        if question3 == "yellow":
            print("You win!")
            question4 = input("Double or keep it?\n").lower()
            if question4 == "keep it":
                print("Alrighty, you get to live")
            else:
                print("LOSER! Game Over")
        elif question3 == "red":
            print("Congrats!  You're in hell. Game over!")
        else:
            print("Game Over")
    else:
        print("Game Over")
else:
    print("Game Over")

