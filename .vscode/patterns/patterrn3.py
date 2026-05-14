#         * 
#       * *
#     * * *
#   * * * *
# * * * * *
n=5
for rows in range(1,n+1):
    for cols in range(1,n-rows+1):
        print(" ",end=" ")
    for k in range(1,rows+1):
        print("*",end=" ")
    print()
