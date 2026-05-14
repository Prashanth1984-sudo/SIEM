#         *
#       * * *
#     * * * * *
#   * * * * * * *
# * * * * * * * * *
n=5
for i in range(1,n+1):
    for j in range(1,10):
        if j>=n-(i-1) and j<=n+(i-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()