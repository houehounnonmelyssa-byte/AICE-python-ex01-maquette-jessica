def solution (board):
      lignes=len(board)
      colonnes=len(board[0])
      f_total = 0

      #Compter le haut et le bas 
      for i in range(lignes):
        for j in range(colonnes):
            if board[i][j] != 0: f_total+=2


      #Compter les faces latérales qui ne touchent aucun batiment
      premiere_ligne , derniere_ligne = board[0] , board[lignes-1]

      for i in range (colonnes) : 
          f_total += premiere_ligne[i]
          f_total += derniere_ligne[i]

          f_total += board[0][i]
          f_total += board[1][i]


      #Compter les faces du plus haut batiment qui dépassent le batiment le plus bas
      for i in range(lignes):
        for j in range(colonnes-1):
            f_total += abs(board[i][j] - board[i][j+1])


      for i in range(lignes-1):
        for j in range(colonnes):
            f_total += abs(board[i][j] - board[i+1][j])


 
      return f_total

print(solution([
[1, 2],
[0, 1],
]))




                





