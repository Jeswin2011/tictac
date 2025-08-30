import random

def player_choice():
    symbol=""
    while symbol not in ["X","O"]:
        symbol=input("Do you want x or o: ").upper()
    if symbol=="X":
        return ("X","O")
    else:
        return ("O","X")



def display_board(board):
    print()
    print(board[0]+"|" +board[1]+"|" +board[2])
    print("-----")
    print(board[3]+"|" +board[4]+"|" +board[5])
    print("-----")
    print(board[6]+"|" +board[7]+"|" +board[8])
    print()


def player_move(board,player_symbol):
    move=-1
    while move not in range(1,10) or not board[move-1].isdigit():
        try:
            move=int(input("Enter your move(1-9)"))
            if move not in range(1,10) or not board[move-1].isdigit():
                print("invalid input, try again")
        except ValueError:
            print("please enter a number between 1 to 9: ")

    board[move-1]=player_symbol


def check_win(board,symbol):
    win_condition=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,6),(0,4,8),(2,4,6)]
    for cond in win_condition:
        if board[cond[0]]==board[cond[1]]==board[cond[2]]==symbol:
            return True
    return False




def check_full(board):
    return all(not spot.isdigit() for spot in board)

def ai_move(board,Ai_symbol,player_symbol):
    for i in range(9):
        if board[i].isdigit():
            board_copy=board.copy()
            board_copy[i]=Ai_symbol
            if check_win(board_copy,Ai_symbol):
                board[i]=Ai_symbol
                return
            

    for i in range(9):
        if board[i].isdigit():
            board_copy=board.copy()
            board_copy[i]=player_symbol
            if check_win(board_copy,player_symbol):
                board[i]=player_symbol
                return
    possible_moves=[i for i in range(9) if board[i].isdigit()]
    move=random.choice(possible_moves)
    board[move]=Ai_symbol


def tic_tac_toe():
    print("Welcome to tic tac toe")
    playername=input("Enter your name: ")
    while True:
        board=["1","2","3","4","5","6","7","8","9"]
        player_symbol,Ai_symbol=player_choice()
        turn="Player"
        game_on=True

        while game_on:
            display_board(board)
            if turn=="Player":
                player_move(board,player_symbol)
                if check_win(board,player_symbol):
                    print("you win"+playername)
                    game_on=False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's tie")
                        break
                    else:
                        turn="AI"
            else:
                ai_move(board,Ai_symbol,player_symbol)
                if check_win(board,Ai_symbol):
                    print("Ai win")
                    game_on=False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's tie")
                        break
                    else:
                        turn="Player"
        play_again=input("do you want to play again? yes/no : ").lower()
        if play_again!="yes":
            print("thank you")
            break


if __name__=="__main__":
    tic_tac_toe()