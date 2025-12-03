# to create mario bricks lol, well to form rows and columns

def main():
    marioBricks(3)
'''
# def marioBricks(size):
#     for i in range(size):
#         row(size)
        
# def row(width):
#     print("#"* width)
'''
def marioBricks(size):
    for _ in range(size):
        print("#" * size)
main()