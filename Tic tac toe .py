#Creating a tic tac toe game


def display_board(board):
    print()
    for i in range(3):
        print("|".join(board[i]))
        if i<2:
         print("-------")




def get_player_move(board,current_player):
    while True:
      try:
        position=int(input("Enter your position(1-9):"))
        if position <1 or position>9:
          print("Please enter a number between 1 and 9")
          continue
      
      
         
        row=(position-1)//3
        column=(position-1)%3
        if board[row][column] !=" ":
           print("Position is already occupied,try again")
           continue
      
        board[row][column]=current_player
        
        break
      except ValueError:
         print("Invalid input!!Please enter a number:")


         





def check_winner(board,current_player):
   for row in range(3):
      if board[row][0]==board[row][1]==board[row][2]==current_player:
         return True
      
   for col in range(3):
      if board[0][col]==board[1][col]==board[2][col]==current_player:
         return True
   if board[0][0]==board[1][1]==board[2][2]==current_player:
      return True
   if board[0][2]==board[1][1]==board[2][0]==current_player:
      return True
   else:
      return False

def check_draw(board):
   for row in board:
      for cell in row:
         if cell==" ":
            return False
         
   return True

def play_game():
   
  board=[
       [" "," "," "],
       [" "," "," "],
       [" "," "," "]
       ]
  Current_Player="O"
  while True:
    
     display_board(board)
     print("Player",Current_Player,"'s turn")
     get_player_move(board,Current_Player)

     if check_winner(board,Current_Player):
            display_board(board)
            print(Current_Player,"wins!!!")
            break
     if check_draw(board):
          display_board(board)
          print("Draw!!!")
          break
     if Current_Player=="X":
       Current_Player="O"
     else:
         Current_Player="X"

def main():
   print("!!!Welcome to the game!!!")
   while True:
     play_game()
     while True:
        ch=input("Do you want to play again yes/no?:").lower()
        if ch=="yes":
           break
        elif ch=="no":
           print("Thanks for playing")
           return
        else:
           print("Invalid choice,Enter yes or no ")
      
      

main()


    
     
  
   
    
    
         
   


