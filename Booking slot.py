def list1():
    try:
        blist = [
    [1, '09:00', '5877RC'],
    [2, '09:30', '9655AS'],
    [3, '10:00', ''],
    [4, '10:30', '8754TT'],
    [5, '11:00', ''],
    [6, '11:30', '8745SD'],
    [7, '13:00', '9635GH'],
    [8, '13:30', ''],
    [9, '14:00', '9874PL'],
    [10, '14:30', '9658SV']]
        found = False
        i = 0
        while found == False:
            if blist[i][2] == '':
                found = True
                i-=1
            i += 1
        if found == False:
            print("-1")
        else:
            print(blist[i][0])

    except Exception as e:
        print("Error occurred:", e )


# [comment]
def main():
    try:
        list1()
           
    except Exception as e:
        print("Error occurred:", e )    

if (__name__ == "__main__"):
    main()
