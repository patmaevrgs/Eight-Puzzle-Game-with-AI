#CMSC 170: BFS AND DFS FOR 8-PUZZLE GAME
#DESCRIPTION: The goal of the exercise is to implement bfs and dfs for solving the eight-puzzle game.
#SUBMITTED BY: PATRICIA MAE I. VARGAS

from tkinter import *
from tkinter import filedialog

#this object contains the puzzle, location of the empty tile, action, and its parent
class puzzleNode:
    def __init__(self, puzzle, empty_loc, action, parent, g_value=0):
        self.puzzle = puzzle
        self.empty_loc = empty_loc
        self.action = action
        self.parent = parent
        self.g_value = g_value
        self.h_value = heuristic(puzzle)
        self.f_value = self.g_value + self.h_value

root = Tk()
root.geometry("400x430")
root.title("CMSC 170: 8-PUZZLE GAME")
screen = Label(root, bg="#808080")
screen.place(x=0, y=0, height=430, width=400)

rowZero = 0
colZero = 0

guide = {0: 1, 1: 2, 2: 3,  #dictionary containing the winning order (position:number)
         3: 4, 4: 5, 5: 6,
         6: 7, 7: 8, 8: 0}  #0 will be the empty tile

guidecopy = {}  #dictionary that will contain the created squares

eposition = None  #the position of the empty tile is uninitialized yet; used to track position of empty tile

#this function writes the steps into the file
def writeSolution(solution):
	filehandle = open("puzzle.out", "w") #opens the file puzzle.out
	for i in solution:
		filehandle.write(i + " ") #it writes the actions made
	filehandle.close() #for closing the file

#using DFS algorithm
def DFSearch():
	initial = puzzleNode(listOfNum, listOfNum.index(0), None, None) #puzzle node is created
	frontier = [initial]
	explored = []
	while len(frontier) != 0: #while the frontier is not empty
		print(len(explored))
		currentState = frontier.pop() #it pops the TOS
		explored.append(currentState) #the TOS is added into explored
		if goalTest(currentState.puzzle): #if the goal is achieved
			traceSolution(currentState) #it traces the solution
			return currentState
		else:
			excludeList = frontier + explored #so that frontier and explored puzzles wont be scanned
			for action in actions(currentState):
				possiblePuzzle, zeroPos = result(copyPuzzle(currentState.puzzle), action) #gets puzzle and empty loc
				if possiblePuzzle not in [puz.puzzle for puz in excludeList]: #if puzzle is not in excludelist
					frontier.append(puzzleNode(possiblePuzzle, zeroPos, action, currentState)) #node is pushed

#this makes another copy of the puzzle board
def copyPuzzle(puz):
	cPuzzle = []
	cPuzzle.extend(puz)
	return cPuzzle

#this is for tracing the solution
def traceSolution(currentState):
	global boardSol
	solution = [] #list that will contain the actions
	while currentState.parent != None: #while parent is not null
		solution.append(currentState.action) #appends the action to list
		currentState = currentState.parent #currentstate is updated
	solution.reverse() #reverses the list
	writeSolution(solution) #writes in file
	boardSol = solution #updates boardSol

#this outputs the path cost
def pathCost(solution):
	return len(solution) #returns the number of swaps/actions made to win

#using BFS algorithm
def BFSearch():
	initial = puzzleNode(listOfNum, listOfNum.index(0), None, None) #puzzlenode is created
	frontier = [initial]
	explored = []
	while len(frontier) != 0: #while the frontier is not empty
		print(len(explored))
		currentState = frontier.pop(0) #dequeue
		explored.append(currentState) #added to explored
		if goalTest(currentState.puzzle): #if puzzle reached goal
			traceSolution(currentState) #traces the solution
			return currentState
		else:
			excludeList = frontier + explored #so that frontier and explored wont be scanned
			for action in actions(currentState):
				possiblePuzzle, zeroPos = result(copyPuzzle(currentState.puzzle), action) #creates puzzle considering action & empty loc
				if possiblePuzzle not in [puz.puzzle for puz in excludeList]: #if puzzle is not in excluded
					frontier.append(puzzleNode(possiblePuzzle, zeroPos, action, currentState)) #enque node

def heuristic(listofnodes): #uses manhattan distance
    goal = [1,2,3,4,5,6,7,8,0] #goal config in a list
    distance = 0 #initializes distance to 0
    for i in range(9):
        if listofnodes[i] != 0:  #if current tile is not the empty tile
            goal_i = goal.index(listofnodes[i])  #finds its index in the goal list
            current_i = i  #find its index in the current list
            #manhattan distance formula (//3 to calculate number of rows of movement needed to reach goal) (%3 calculates number of columns of movement needed to reach goal)
            distance += abs(goal_i - current_i) // 3 + abs(goal_i - current_i) % 3 #//3 & %3 for difference in row&column positions
    return distance

def Astar():
      initial = puzzleNode(listOfNum, listOfNum.index(0), None, None) #creates an initial puzzleNode object representing the starting state of the puzzle
      openlist = [initial] #openlist is initialized with initial node; contains nodes candidate for expansion
      closedlist = [] #list that will contain nodes that are already explored
      while len(openlist) != 0: #while openlist is not empty
            print(len(closedlist))
            bestnode = removeminF(openlist) #bestnode = node w/ the minimum fvalue in openlist
            closedlist.append(bestnode)  #bestnode is moved from openlist to closedlist since it's already explored
            if goalTest(bestnode.puzzle): #if puzzle reached goal
                traceSolution(bestnode) #traces the solution
                return bestnode #search terminates and best solution is found
            else:
                for action in actions(bestnode): 
                      possiblePuzzle, zeroPos = result(copyPuzzle(bestnode.puzzle), action)  #creates puzzle considering action & empty loc
                      #checks if each successor state is not already in both the openlist and closedlist
                      x = puzzleNode(possiblePuzzle, zeroPos, action, bestnode, bestnode.g_value + 1)
                      in_openlist = any(puz.puzzle == x.puzzle and puz.g_value <= x.g_value for puz in openlist)
                      in_closedlist = any(puz.puzzle == x.puzzle and puz.g_value <= x.g_value for puz in closedlist)
                      if not in_closedlist and (not in_openlist or (in_openlist and x.g_value < puz.g_value for puz in openlist)):
                            x.parent = bestnode
                            openlist.append(x) #new node is added to openlist, and the search continues

#returns the node with the minimum fvalue
def removeminF(listofnodes):
    minimumf = float('inf')
    for i in listofnodes:
        if i.f_value < minimumf:
            minimumf = i.f_value
            minimum = i #minimum will be the node w/ minimum f value in the list
    listofnodes.remove(minimum) #removes the minimum node from the list so that it wont be considered again for future iterations
    return minimum #returns the minimum node

def chooseFile():
    global listOfNum
    global guidecopy
    global eposition
    global inGame

    file = filedialog.askopenfilename(filetypes=[("All Files", "*.*")])  #accepts all input file types
    if file:
        with open(file, "r") as f:
            inputlines = f.readlines()
            listOfNum = []  #resets puzzle config
            for i in inputlines:
                digits = i.strip().split()
                for a in digits:
                    listOfNum.append(int(a))

        guidecopy = {}  #resets the guidecopy
        for i in range(9):
            guidecopy[i] = listOfNum[i]

        eposition = listOfNum.index(0)  #resets the empty tile position
        creategrid()  #reloads the puzzle
        inGame = True  #sets inGame back to True

#returns resulting puzzle considering action made and empty loc				
def result(curState, action):
    indexZero = curState.index(0) #variable indexZero = index of list with 0 as value

    if action == "U": #Up action
	    curState[indexZero] = curState[indexZero-3]
	    curState[indexZero -3] = 0
	    return curState, indexZero-3
    elif action == "R": #Right action
	    curState[indexZero] = curState[indexZero +1]
	    curState[indexZero +1] = 0
	    return curState, indexZero +1
    elif action == "D": #Down action
	    curState[indexZero] = curState[indexZero +3]
	    curState[indexZero +3] = 0
	    return curState, indexZero +3
    elif action == "L": #Left action
	    curState[indexZero] = curState[indexZero -1]
	    curState[indexZero -1] = 0
	    return curState, indexZero -1
    return None
	
#returns valid actions that can be made in puzzle
def actions(curState):
	viableActions = [] #list that will contain the valid actions
	if curState.empty_loc not in [0,1,2]: #0 is not in top
	    viableActions.append("U")
	if curState.empty_loc not in [2,5,8]: #0 is not in right
		viableActions.append("R")
	if curState.empty_loc not in [6,7,8]: #0 is not in bottom
		viableActions.append("D")
	if curState.empty_loc not in [0,3,6]: #0 is not in left
		viableActions.append("L")
	return viableActions

#checks if user has won
def goalTest(puzzle):
	winList = list(range(1,9)) #list with elements from 1 to 9
	winList.append(0) #appends list for it to be the winning list
	if puzzle == winList: #if puzzle is equal to winning list, user has won
		return True
	else:
		return False

#calls dfs, bfs, or astar function when solve button is clicked
def solve():
    global inGame
    global indexSol
    indexSol = 0 #resets indexSol
    resetGrid() #resets the grid
    inGame = False #updates inGame
    currentMethod = clicked.get() #gets the option selected by the user
    if currentMethod == "BFS":
	    BFSearch()
    elif currentMethod == "DFS":
	    DFSearch()
    else:
        Astar()
    solveButton.configure(text="Next", command = nextClick) #updates solvebutton, it becomes next

#when next button is clicked
def nextClick():
    global indexSol
    global boardSol
    global listOfNum
    lenSolution = pathCost(boardSol)   #gets path cost

    if indexSol < lenSolution:
        action = boardSol[indexSol]
        if action == "U":
            moveEmptyTile(-1, 0)  #moves empty tile up
        elif action == "R":
            moveEmptyTile(0, 1)  #moves empty tile right
        elif action == "D":
            moveEmptyTile(1, 0)  #moves empty tile down
        elif action == "L":
            moveEmptyTile(0, -1)  #moves empty tile left

        indexSol = indexSol+1 #increments indexSol

        if indexSol == lenSolution: #if solution is done
            checkIfWon()    #shows user has won
            top = Toplevel(root)
            top.geometry("200x100")
            top.title("Path Cost")
            Label(top, text="Path Cost:", font=20, fg='pink', bg='gray').place(x=50,y=30)
            Label(top, text=lenSolution, font=20, fg='pink', bg='gray').place(x=50,y=60)

    
#resets the puzzle board
def resetGrid():
    global guidecopy
    global eposition
    global inGame

    for i in range(9):
        guidecopy[i] = listOfNum[i]

    eposition = listOfNum.index(0)  #resets the empty tile position
    creategrid()  #reloads the puzzle
    inGame = True  #sets inGame back to True

#handles the movement of empty tile
def moveEmptyTile(row_delta, col_delta):
    global eposition    #stores the current position of empty tile in puzzle grid
    global guidecopy  #representation of current state of grid

    row, col = divmod(eposition, 3) #calculates row and col indices of empty tile based on eposition (its current position)
    new_row, new_col = row + row_delta, col + col_delta #calculates new row and col indices of empty tile based on row delta and col delta
    #determines in which direction empty tile should move

    if 0 <= new_row < 3 and 0 <= new_col < 3: #checks if new row and col are within the valid range of 3x3 grid, bawal lumampas ng bounds empty tile
        new_position = new_row * 3 + new_col #calculates new position in 3x3 grid
        guidecopy[eposition], guidecopy[new_position] = guidecopy[new_position], guidecopy[eposition] #visually represents movement of empty tile within grid
        creategrid() #updates puzzle grid
        checkIfWon()  #checks if user has won
        eposition = new_position #updates eposition to the new position of empty tile

def solvable(listofsquares): #this function will show if the puzzle config is solvable or not
    inv = 0 #number of inversions is initially 0
    for i in range(8): #for every tile/square
        for j in range(i + 1, 9): #for every tile/square in the right of i, excluding 0
            if listofsquares[i]>listofsquares[j] and listofsquares[i]!=0 and listofsquares[j]!=0:
                inv = inv+1 #counts the inversions
    return inv%2 == 0 #if the value of inversions is even then the puzzle is solvable

def clickable(position): #this function checks if the tile is clickable or not
    if eposition is None: #if there's no empty tile then it returns false
        return False #meaning: not clickable
    row, column = divmod(position, 3) #calculates the row and column indices of the tile
    erow, ecolumn = divmod(eposition, 3) 
    #if they're in the same row and adjacent in the same row or they're in the same column and adjacent in the same column
    return (row == erow and abs(column - ecolumn) == 1) or (column == ecolumn and abs(row - erow) == 1) #then it's clickable


#when puzzle config is not solvable
def cannotsolve():
    return None

def checkIfWon():   #function that checks if the player has won the game
    if guidecopy == guide:   #if the player successfully matched the grid in guide, he/she wins
        winnertext = Label(root, text="YOU WON!", font=40, fg='black', bg='pink', compound='center')
        winnertext.place(x=50, y=50, height=300, width=300)

def swap(m):    #function that swaps the empty square to the square being clicked 
    global eposition, rowZero, colZero    #eposition is a global variable & it represents the position of empty tile in grid
    if clickable(m):    #if clickable, swap function can proceed
        position = 0    
        for i in guidecopy:
            if guidecopy[i] == 0:  #gets the position of the empty square
                position = i
        erow, ecolumn = divmod(eposition, 3)
        rowZero, colZero = divmod(position, 3)
        guidecopy[position] = guidecopy[m] #swaps the position of the empty square to the square being clicked
        guidecopy[m] = 0  
        eposition = m
        creategrid()    #updates the screen board
        checkIfWon()    #check if the player has won after his or her move

def creategrid():    #function that creates the grid/board played by the user
    for i in guidecopy:
        def checkIf0(a, b):
            if guidecopy[i] == 0:  #changes the ui of 9 to a plain empty color for easy distinguishability
                square = Button(root, bg="pink")
                square.place(height=100, width=100, y=50+b, x=50+(a % 3 * 100))
        if i < 3:   #if position is among the top layer
            square = Button(root, text=guidecopy[i], font=500, command=lambda m=i: swap(m))
            checkIf0(i, 0)
            square.place(y=50, x=50+(i % 3 * 100), height=100, width=100)
        elif i < 6: #if position is among the 2nd layer
            square = Button(root, text=guidecopy[i], font=500, command=lambda m=i: swap(m))
            checkIf0(i, 100)
            square.place(y=150, x=50+(i % 3 * 100), height=100, width=100)
        else:   #if position is among the 3rd layer
            square = Button(root, text=guidecopy[i], font=500, command=lambda m=i: swap(m))
            checkIf0(i, 200)
            square.place(y=250, x=50+(i % 3 * 100), height=100, width=100)

with open("puzzle.in", "r") as file: #reads inputs from puzzle.in file
    inputlines = file.readlines()

clicked = StringVar()
clicked.set("BFS")  # Default to BFS
search_algorithm_label = Label(root, text="Select:")
search_algorithm_label.place(x=50, y=350, width=100)
search_algorithm_menu = OptionMenu(root, clicked, "BFS", "DFS", "AStar")
search_algorithm_menu.place(x=152, y=345)
solveButton = Button(root, text="Solve", command=solve)
solveButton.place(x=250, y=350, width=100)
choosefile = Button(root, text="Choose File", command=chooseFile)
choosefile.place(x=50, y=375, width=100)

listOfNum = [] #list containing the numbers inputted by the player for creating the board
for line in inputlines:
    digits = line.strip().split()   #gets the numbers from puzzle.in file
    for a in digits:
        listOfNum.append(int(a))    #adds number to list

if solvable(listOfNum): #if puzzle config is solvable
    svbl = Label(root, text="This puzzle board is solvable, goodluck!", font=20, fg='pink', bg='gray')
    svbl.place(x=50, y=0, height=65, width=300)
    for i in range(0, 9):
        guidecopy[i] = listOfNum[i] #will contain the list

    eposition = listOfNum.index(0)  #sets initial position of empty tile
    creategrid()    #creates the grid/board
else:   #if not solvable, player can't play and it will tell the user that the puzzle is not solvable
    notsvbl = Label(root, text="This puzzle board is not solvable, \nplease edit the numbers inputted \nin order to play.", font=30, fg='black', bg='pink')
    notsvbl.place(x=50, y=49, height=300, width=300)
    solveButton.configure(text="Cannot solve",command="cannotsolve")

root.mainloop()
