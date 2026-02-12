def fun():
        l= [[1, 2], [3, 4], [5, 6]]
        update_list=list(map(lambda sub : [x+5 for x in sub],l))
        print(update_list)
fun( )