def display_board(board):
    for index, row in enumerate(board):
        for j in row:
            print(j, end="|")
        print()
        if index != 2:
            print("------")
def check_winner(board):
    
    if board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X":
        return "X"
    if board[1][0] == "X" and board[1][1] == "X" and board[1][2] == "X":
        return "X"
    if board[2][0] == "X" and board[2][1] == "X" and board[2][2] == "X":
        return "X"

    
    if board[0][0] == "O" and board[0][1] == "O" and board[0][2] == "O":
        return "O"
    if board[1][0] == "O" and board[1][1] == "O" and board[1][2] == "O":
        return "O"
    if board[2][0] == "O" and board[2][1] == "O" and board[2][2] == "O":
        return "O"

    
    if board[0][0] == "X" and board[1][0] == "X" and board[2][0] == "X":
        return "X"
    if board[0][1] == "X" and board[1][1] == "X" and board[2][1] == "X":
        return "X"
    if board[0][2] == "X" and board[1][2] == "X" and board[2][2] == "X":
        return "X"

    
    if board[0][0] == "O" and board[1][0] == "O" and board[2][0] == "O":
        return "O"
    if board[0][1] == "O" and board[1][1] == "O" and board[2][1] == "O":
        return "O"
    if board[0][2] == "O" and board[1][2] == "O" and board[2][2] == "O":
        return "O"

    
    if board[0][0] == "X" and board[1][1] == "X" and board[2][2] == "X":
        return "X"
    if board[0][2] == "X" and board[1][1] == "X" and board[2][0] == "X":
        return "X"

    
    if board[0][0] == "O" and board[1][1] == "O" and board[2][2] == "O":
        return "O"
    if board[0][2] == "O" and board[1][1] == "O" and board[2][0] == "O":
        return "O"

    return None
def check_draw(board):
    for row in board:
        for j in row:
            if isinstance(j, int):
                return False
    return True

player1 = "X"
player2 = "O"
while True:
    l = [[1,2,3],[4,5,6],[7,8,9]]
    display_board(l)
    
    current_player = "X"

    while True: 
        if current_player == "X":
            print("player1 - play now")
    
        else:
            print("player2 - play now")  
    
         
        try:
            position = int(input("Enter Your position"))

        except ValueError:
                print("Please enter numbers only")
                continue
       
        if (position < 1) or (position > 9):
            print("NOT VALID" "Please Enter Valid Number")
            continue
        
        row_index = (position - 1)//3  
        col_index = (position - 1)%3


        if l[row_index][col_index] == "X":
            print("choose another one this is already occupied")
            continue
 
        elif l[row_index][col_index] == "O":
            print("choose another one this is already occupied")  
            continue      
        
        else:
            l[row_index][col_index]= current_player
            display_board(l) 
            
        if current_player == "X" :
            current_player = "O" 
        else:
            current_player = "X"
            
        winner = check_winner(l)

        if winner == "X":
            print("Player 1 X WIN")
            break
        elif winner == "O":
            print("Player 2 O WIN")
            break    
            
        if check_draw(l):
         print("MATCH DRAW")
         break
    again = input("Do you want to play again? (yes/no): ")
    if again.lower() != "yes":
     break