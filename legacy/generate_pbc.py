#!/usr/bin/env python
# coding: utf-8

# #  概述

# ## 输入：rawInp 文件

# ## 输出：pbc.txt

# # 第零步：抽取各种信息

# ## 0-1：读取 raw inp 文件

# In[1]:


rawInpName = '../input/rve_gr100_vox40.inp'


# ## 0-2：获得 surface nodeset (done)
# 此时的 surface 包含了 edge 和 vertex

# ### x0

# In[2]:


### calculate nset_Left,nset_Right,nset_Bottom,nset_Top,nset_Rear,nset_Front

# Open file for reading
with open(rawInpName, 'r') as f:
    # Read in all the lines of the file
    lines = f.readlines()
# #####################################################################
#
# nset x0 -> equivalent to Left
#
# #####################################################################
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Left     = []
nodeInfo_Left = []


# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[1])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value < min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[1]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Left.append(line[0])
        # 
        nodeInfo_Left.append(line)
#
# 一个极其重要的排序过程 
#        
nodeInfo_Left_sorted = sorted(nodeInfo_Left,key = lambda x: x[1])
nodeInfo_Left_sorted = sorted(nodeInfo_Left_sorted,key = lambda x: x[2])
nodeInfo_Left_sorted = sorted(nodeInfo_Left_sorted,key = lambda x: x[3])

nset_Left_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Left_sorted:
    nset_Left_sorted.append(i[0])

    
#print(nset_Left_sorted)
# Print out the resulting list
print("The values of nset_Left are:", nset_Left)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=x0"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Left):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Left) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')


# ### x1

# In[3]:


# #####################################################################
#
# nset x1-> equivalent to Right
#
# #####################################################################
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Right = []
nodeInfo_Right = []

# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[1])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value > min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[1]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Right.append(line[0])
        nodeInfo_Right.append(line)
#
# 一个极其重要的排序过程 
#  
nodeInfo_Right_sorted = sorted(nodeInfo_Right,key = lambda x: x[1])
nodeInfo_Right_sorted = sorted(nodeInfo_Right_sorted,key = lambda x: x[2])
nodeInfo_Right_sorted = sorted(nodeInfo_Right_sorted,key = lambda x: x[3])

nset_Right_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Right_sorted:
    nset_Right_sorted.append(i[0])

# Print out the resulting list
print("The values of nset_Right are:", nset_Right)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=x1"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Right):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Right) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')


# ### y0

# In[4]:


#
# #####################################################################
#
# nset y0-> equivalent to Bottom
#
# #####################################################################
#
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Bottom = []
nodeInfo_Bottom = []

# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[2])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value < min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[2]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Bottom.append(line[0])
        # 
        nodeInfo_Bottom.append(line)
#
# 一个极其重要的排序过程 
#        
nodeInfo_Bottom_sorted = sorted(nodeInfo_Bottom,key = lambda x: x[1])
nodeInfo_Bottom_sorted = sorted(nodeInfo_Bottom_sorted,key = lambda x: x[2])
nodeInfo_Bottom_sorted = sorted(nodeInfo_Bottom_sorted,key = lambda x: x[3])
#
#
nset_Bottom_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Bottom_sorted:
    nset_Bottom_sorted.append(i[0])

    
# Print out the resulting list
print("The values of nset_Bottom are:", nset_Bottom)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=y0"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Bottom):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Bottom) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')



# ### y1

# In[5]:


# #####################################################################
#
# nset y1-> equivalent to Top
#
# #####################################################################
#
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Top = []
nodeInfo_Top = []

# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[2])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value > min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[2]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Top.append(line[0])
        # 
        nodeInfo_Top.append(line)
#
# 一个极其重要的排序过程 
#        
nodeInfo_Top_sorted = sorted(nodeInfo_Top,key = lambda x: x[1])
nodeInfo_Top_sorted = sorted(nodeInfo_Top_sorted,key = lambda x: x[2])
nodeInfo_Top_sorted = sorted(nodeInfo_Top_sorted,key = lambda x: x[3])
#
#
nset_Top_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Top_sorted:
    nset_Top_sorted.append(i[0])

# Print out the resulting list
print("The values of nset_Top are:", nset_Top)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=y1"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Top):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Top) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')


# ### z0

# In[6]:


# #####################################################################
#
# nset z0-> equivalent to Rear
#
# #####################################################################
#
#
#
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Rear = []
nodeInfo_Rear = []

# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[3])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value < min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[3]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Rear.append(line[0])
        # 
        nodeInfo_Rear.append(line)
#
# 一个极其重要的排序过程 
#        
nodeInfo_Rear_sorted = sorted(nodeInfo_Rear,key = lambda x: x[1])
nodeInfo_Rear_sorted = sorted(nodeInfo_Rear_sorted,key = lambda x: x[2])
nodeInfo_Rear_sorted = sorted(nodeInfo_Rear_sorted,key = lambda x: x[3])
#
#
nset_Rear_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Rear_sorted:
    nset_Rear_sorted.append(i[0])

    
# Print out the resulting list
print("The values of nset_Rear are:", nset_Rear)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=z0"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Rear):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Rear) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')



# ### z1

# In[7]:


# #####################################################################
#
# nset z1-> equivalent to Front
#
# #####################################################################
#
#
#
# 
# Initialize a flag to indicate if we are currently within the desired block of lines
within_block = False

# Initialize an empty list to store the lines within the block
block_lines = []

# Loop over all the lines in the file
for line in lines:
    # If we encounter the starting string, set the within_block flag to true
    if "*Node" in line:
        within_block = True
    # If we've already encountered the starting string but now encounter the ending string,
    # break out of the loop since we have found all the desired lines
    elif "*ELEMENT" in line and within_block:
        break
    # If we are currently within the block, add the current line to the list of block_lines
    elif within_block:
        block_lines.append(line)
# # Print out all the lines within the block
# for line in block_lines:
#     print(line.strip())
# Initialize an empty list to store the separate items in each line
# Initialize an empty list to store the separated items from each line
separated_lines = []

# Loop over each line in the block of lines
for line in block_lines:
    # Split the line into separate items using comma as the delimiter
    items = line.strip().split(",")
    # Add the separated items to the list of separated lines
    separated_lines.append(items)
# for line in separated_lines:
#     print(line)

# Initialize an empty list to hold the first values of lines where the second value is the minimum
nset_Front = []
nodeInfo_Front = []

# Initialize a variable to hold the current minimum value found
min_value = None

# Loop over each line in the list of separated lines
for line in separated_lines:
    # Get the second item from the current line and convert it to an integer
    value = float(line[3])

    # If this is the first value we've seen, set it to be the min
    if min_value is None:
        min_value = value

    # Otherwise, compare it with the current min and update if necessary
    elif value > min_value:
        min_value = value

# Now that we know the minimum value, loop over the lines again and find the corresponding first values
for line in separated_lines:
    # Check if the second item in the current line matches the minimum value
    if float(line[3]) == min_value:
        # If so, add the first value to the nset_Left list
        nset_Front.append(line[0])
        # 
        nodeInfo_Front.append(line)
#
# 一个极其重要的排序过程 
#        
nodeInfo_Front_sorted = sorted(nodeInfo_Front,key = lambda x: x[1])
nodeInfo_Front_sorted = sorted(nodeInfo_Front_sorted,key = lambda x: x[2])
nodeInfo_Front_sorted = sorted(nodeInfo_Front_sorted,key = lambda x: x[3])
#
#
nset_Front_sorted = []
#print(nodeInfo_Left_sorted[1][0])
for i in nodeInfo_Front_sorted:
    nset_Front_sorted.append(i[0])

 
# Print out the resulting list
print("The values of nset_Front are:", nset_Front)

# Open a new file called "output.txt" for writing
with open('../output/boundary_nsets.txt', 'a+') as f:
    f.write("*Nset,nset=z1"+'\n')
    # Loop over each value in nset_Left
    for i, value in enumerate(nset_Front):
        # If this is not the first value and it is divisible by 16
        if i != 0 and i % 16 == 0:
            # Add a newline character before writing the current value
            f.write('\n')
            
        # Write the current value to the file
        f.write(value)
        
        # If this is not the last value and it is not the 16th value of a line
        if i != len(nset_Front) - 1 and (i + 1) % 16 != 0:
            # Add a comma after writing the current value
            f.write(',')
    f.write('\n')


# ## 0-3：获得 edge nodeset
# 此时的 edge 包含了 vertex
# 
# 方法：两两 surface 求相同的节点即为交线处的节点

# In[8]:


# def find_repeated_elements_coords(list1, list2):

#     # Extract the first column from each list
#     column1_list1 = [item[0] for item in list1]
#     column1_list2 = [item[0] for item in list2]

#     # Find the common elements in the first column
#     common_elements = set(column1_list1).intersection(column1_list2)
#     # Initialize resList to store the common elements along with their entire rows
#     resList = []

#     # Find the rows in list1 that have common elements in the first column
#     for row in list1:
#         if row[0] in common_elements:
#             resList.append(row)

#     return resList


# # Sample lists (replace these with your actual lists)
# # nodeInfo_Left_sorted
# list1 = [[1, 11, 111, 1111],
#          [2, 22, 222, 2222],
#          [3, 33, 333, 3333],
#          [4, 44, 444, 4444]]

# list2 = [[3, 333, 3333, 33333],
#          [4, 44, 444, 4444],
#          [5, 55, 555, 5555],
#          [6, 66, 666, 6666]]

# # # Extract the first column from each list
# # column1_list1 = [item[0] for item in list1]
# # column1_list2 = [item[0] for item in list2]

# # # Find the common elements in the first column
# # common_elements = set(column1_list1).intersection(column1_list2)

# # # Initialize resList to store the common elements along with their entire rows
# # resList = []

# # # Find the rows in list1 that have common elements in the first column
# # for row in list1:
# #     if row[0] in common_elements:
# #         resList.append(row)

# # # Find the rows in list2 that have common elements in the first column
# # for row in list2:
# #     if row[0] in common_elements:
# #         resList.append(row)
# resList = find_repeated_elements_coords(nodeInfo_Left_sorted,nodeInfo_Top_sorted)
# # Print the result
# print("Common elements in the first column:")
# print(resList)


# In[9]:


# def find_repeated_elements(list1, list2):
#     # Find the common elements between the two lists using set intersection
#     common_elements = set(list1).intersection(list2)

#     # Convert the set back to a list to get the repeated elements
#     repeated_elements = list(common_elements)

#     return repeated_elements
# #
# #
# T1_hasVertex = []
# T2_hasVertex = []
# T3_hasVertex = []
# T4_hasVertex_sorted_sorted_sorted_sorted_sorted = []
# #
# B1_hasVertex = []
# B2_hasVertex = []
# B3_hasVertex = []
# B4_hasVertex = []
# #
# M1_hasVertex = []
# M2_hasVertex = []
# M3_hasVertex = []
# M4_hasVertex = []

# # nodeInfo_Left_sorted
# #
# T1_hasVertex = find_repeated_elements(nset_Top_sorted,nset_Front_sorted)
# # print(T1)
# T2_hasVertex = find_repeated_elements(nset_Top_sorted,nset_Right_sorted)
# T3_hasVertex = find_repeated_elements(nset_Top_sorted,nset_Rear_sorted)
# T4_hasVertex = find_repeated_elements(nset_Top_sorted,nset_Left_sorted)
# #
# #
# B1_hasVertex = find_repeated_elements(nset_Bottom_sorted,nset_Front_sorted)
# B2_hasVertex = find_repeated_elements(nset_Bottom_sorted,nset_Right_sorted)
# B3_hasVertex = find_repeated_elements(nset_Bottom_sorted,nset_Rear_sorted)
# B4_hasVertex = find_repeated_elements(nset_Bottom_sorted,nset_Left_sorted)
# #
# #
# M1_hasVertex = find_repeated_elements(nset_Left_sorted,nset_Front_sorted)
# M2_hasVertex = find_repeated_elements(nset_Right_sorted,nset_Front_sorted)
# M3_hasVertex = find_repeated_elements(nset_Right_sorted,nset_Rear_sorted)
# M4_hasVertex = find_repeated_elements(nset_Left_sorted,nset_Rear_sorted)


# In[10]:


def find_repeated_elements_coords(list1, list2):

    # Extract the first column from each list
    column1_list1 = [item[0] for item in list1]
    column1_list2 = [item[0] for item in list2]

    # Find the common elements in the first column
    common_elements = set(column1_list1).intersection(column1_list2)
    # Initialize resList to store the common elements along with their entire rows
    resList = []

    # Find the rows in list1 that have common elements in the first column
    for row in list1:
        if row[0] in common_elements:
            resList.append(row)

    return resList
def getNode(edge_hasVertex_coords,edge_hasVertex):
    # edge_hasVertex = []
    for i in edge_hasVertex_coords:
        edge_hasVertex.append(i[0])
    return edge_hasVertex

#
#
T1_hasVertex_coords = []
T2_hasVertex_coords = []
T3_hasVertex_coords = []
T4_hasVertex_coords = []
#
B1_hasVertex_coords = []
B2_hasVertex_coords = []
B3_hasVertex_coords = []
B4_hasVertex_coords = []
#
M1_hasVertex_coords = []
M2_hasVertex_coords = []
M3_hasVertex_coords = []
M4_hasVertex_coords = []

# 
#
T1_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Top_sorted,nodeInfo_Front_sorted)
# print(T1)
T2_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Top_sorted,nodeInfo_Right_sorted)
T3_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Top_sorted,nodeInfo_Rear_sorted)
T4_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Top_sorted,nodeInfo_Left_sorted)
#
#
B1_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Bottom_sorted,nodeInfo_Front_sorted)
B2_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Bottom_sorted,nodeInfo_Right_sorted)
B3_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Bottom_sorted,nodeInfo_Rear_sorted)
B4_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Bottom_sorted,nodeInfo_Left_sorted)
#
#
M1_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Left_sorted,nodeInfo_Front_sorted)
M2_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Right_sorted,nodeInfo_Front_sorted)
M3_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Right_sorted,nodeInfo_Rear_sorted)
M4_hasVertex_coords = find_repeated_elements_coords(nodeInfo_Left_sorted,nodeInfo_Rear_sorted)

#
#
T1_hasVertex_sorted = []
T1_hasVertex_sorted = getNode(T1_hasVertex_coords,T1_hasVertex_sorted)
T2_hasVertex_sorted = []
T2_hasVertex_sorted = getNode(T2_hasVertex_coords,T2_hasVertex_sorted)
T3_hasVertex_sorted = []
T3_hasVertex_sorted = getNode(T3_hasVertex_coords,T3_hasVertex_sorted)
T4_hasVertex_sorted = []
T4_hasVertex_sorted = getNode(T4_hasVertex_coords,T4_hasVertex_sorted)
#
B1_hasVertex_sorted = []
B1_hasVertex_sorted = getNode(B1_hasVertex_coords,B1_hasVertex_sorted)
B2_hasVertex_sorted = []
B2_hasVertex_sorted = getNode(B2_hasVertex_coords,B2_hasVertex_sorted)
B3_hasVertex_sorted = []
B3_hasVertex_sorted = getNode(B3_hasVertex_coords,B3_hasVertex_sorted)
B4_hasVertex_sorted = []
B4_hasVertex_sorted = getNode(B4_hasVertex_coords,B4_hasVertex_sorted)
#
M1_hasVertex_sorted = []
M1_hasVertex_sorted = getNode(M1_hasVertex_coords,M1_hasVertex_sorted)
M2_hasVertex_sorted = []
M2_hasVertex_sorted = getNode(M2_hasVertex_coords,M2_hasVertex_sorted)
M3_hasVertex_sorted = []
M3_hasVertex_sorted = getNode(M3_hasVertex_coords,M3_hasVertex_sorted)
M4_hasVertex_sorted = []
M4_hasVertex_sorted = getNode(M4_hasVertex_coords,M4_hasVertex_sorted)
#


# ## 0-4：获得 vertex (true)
# 两两 edge 求相同的节点即为 vertex 节点

# In[11]:


def find_repeated_elements(list1, list2, list3):
    # Find the common elements between all three lists using set intersection
    common_elements = set(list1).intersection(list2, list3)

    # Convert the set back to a list to get the repeated elements
    repeated_elements = list(common_elements)

    return repeated_elements



V1 = []
V2 = []
V3 = []
V4 = []

H1 = []
H2 = []
H3 = []
H4 = []

#
V1 = find_repeated_elements(M1_hasVertex_sorted,B1_hasVertex_sorted,B4_hasVertex_sorted)
V2 = find_repeated_elements(B1_hasVertex_sorted,B2_hasVertex_sorted,M2_hasVertex_sorted)
V3 = find_repeated_elements(T1_hasVertex_sorted,M2_hasVertex_sorted,T2_hasVertex_sorted)
V4 = find_repeated_elements(M1_hasVertex_sorted,T1_hasVertex_sorted,T4_hasVertex_sorted)

H1 = find_repeated_elements(B4_hasVertex_sorted,M4_hasVertex_sorted,B3_hasVertex_sorted)
H2 = find_repeated_elements(B2_hasVertex_sorted,B3_hasVertex_sorted,M3_hasVertex_sorted)
H3 = find_repeated_elements(T2_hasVertex_sorted,T3_hasVertex_sorted,M3_hasVertex_sorted)
H4 = find_repeated_elements(T4_hasVertex_sorted,M4_hasVertex_sorted,T3_hasVertex_sorted)


# ## 0-5：获得 edge nodeset（true）
# 将 edge nodeset 减去所包含的 vertex 即可获得

# In[12]:


#
# 注意，这个函数会将 main_list 中的内容也修改
# 
def remove_lists_from_list(main_list, lists_to_remove):
    tmp = main_list
    for sublist in lists_to_remove:
        for item in sublist:
            if item in tmp:
                tmp.remove(item)
    return tmp

#
#
T1 = []
T2 = []
T3 = []
T4 = []
#
B1 = []
B2 = []
B3 = []
B4 = []
#
M1 = []
M2 = []
M3 = []
M4 = []

#
T1 = remove_lists_from_list(T1_hasVertex_sorted, [V3,V4])
T2 = remove_lists_from_list(T2_hasVertex_sorted, [V3,H3])
T3 = remove_lists_from_list(T3_hasVertex_sorted, [H3,H4])
T4 = remove_lists_from_list(T4_hasVertex_sorted, [V4,H4])

#
B1 = remove_lists_from_list(B1_hasVertex_sorted, [V1,V2])
B2 = remove_lists_from_list(B2_hasVertex_sorted, [V2,H2])
B3 = remove_lists_from_list(B3_hasVertex_sorted, [H1,H2])
B4 = remove_lists_from_list(B4_hasVertex_sorted, [V1,H1])

#
M1 = remove_lists_from_list(M1_hasVertex_sorted, [V1,V4])
M2 = remove_lists_from_list(M2_hasVertex_sorted, [V2,V3])
M3 = remove_lists_from_list(M3_hasVertex_sorted, [H2,H3])
M4 = remove_lists_from_list(M4_hasVertex_sorted, [H1,H4])


# ## 0-6：获得更新后的 surface nodeset (true)
# 通过 surface nodeset 减去 { edge nodeset（true) 和 vertex }

# In[13]:


Front = []
Rear  = []
Left  = []
Right = []
Top   = []
Bottom= []

#
Front = remove_lists_from_list(nset_Front_sorted, [B1,V1,M1,V4,T1,V3,M2,V2])
Rear  = remove_lists_from_list(nset_Rear_sorted,  [B3,H1,M4,H4,T3,H3,M3,H2])
Top   = remove_lists_from_list(nset_Top_sorted,   [T1,V4,T4,H4,T3,H3,T2,V3])
Bottom= remove_lists_from_list(nset_Bottom_sorted,[B1,V1,B4,H1,B3,H2,B2,V2])
Left  = remove_lists_from_list(nset_Left_sorted,  [B4,V1,M1,V4,T4,H4,M4,H1])
Right = remove_lists_from_list(nset_Right_sorted, [B2,V2,M2,V3,T2,H3,M3,H2])


# ## 0-7：排序，确保对应关系
# 
# 暂时不需要排序了，因为在0-0 到0-5 阶段已经进行了排序

# # 第一步：写 surface nodeset 的 nset 和 约束 

# ## 1-1

# In[14]:


import sys

pbcFile = open('../output/pbc_equations.txt', 'w')
#
# 将 vertex 的 nset 建立好，因为后续的所有的 equation 约束都与 vertex 的
# nset 是相关的
#
pbcFile.write('**\n')
pbcFile.write('** ****************** vertices starts ******************'+'\n')
pbcFile.write('**\n')
pbcFile.write('*Nset, nset=V1_Node_' +
                      str(V1[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=V2_Node_' +
                      str(V2[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=V3_Node_' +
                      str(V3[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=V4_Node_' +
                      str(V4[0])+', instance=Part-1-1'+'\n')
#
pbcFile.write('*Nset, nset=H1_Node_' +
                      str(H1[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=H2_Node_' +
                      str(H2[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=H3_Node_' +
                      str(H3[0])+', instance=Part-1-1'+'\n')
pbcFile.write('*Nset, nset=H4_Node_' +
                      str(H4[0])+', instance=Part-1-1'+'\n')
pbcFile.write('**\n')
pbcFile.write('** ****************** vertices ends ******************'+'\n')
pbcFile.write('**\n')

# 
#
# Front 和 Rear 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ Front-Rear constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(Front) != len(Rear):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(Front)):
        # print(i)
        # 建立节点的 nset
        pbcFile.write('*Nset, nset=FrontNode_' +
                      str(Front[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Front[i])+','+'\n')
        pbcFile.write('*Nset, nset=RearNode_' +
                      str(Rear[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Rear[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
        #pbcFile.write('** Constraint: FrontNode_'+str(Front[i])+' <---> RearNode_'+str(Rear[i])+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RearNode_'  + str(Rear[i])+ ', 1, 1.'+'\n')
        pbcFile.write('FrontNode_' + str(Front[i])+', 1, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RearNode_'  + str(Rear[i])+ ', 2, 1.'+'\n')
        pbcFile.write('FrontNode_' + str(Front[i])+', 2, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2, 1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RearNode_'  + str(Rear[i])+ ', 3, 1.'+'\n')
        pbcFile.write('FrontNode_' + str(Front[i])+', 3, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3, 1.'+'\n')
        # 建立这两个 nset 的约束
pbcFile.write('**\n')
pbcFile.write('** ************ Front-Rear constraints ends ************'+'\n')
pbcFile.write('**\n')


# ## 1-2

# In[15]:


# 
#
# Front 和 Rear 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ Bottom-Top constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(Bottom) != len(Top):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(Bottom)):
        # print(i)
        # 建立节点的 nset
        pbcFile.write('*Nset, nset=BottomNode_' +
                      str(Bottom[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Bottom[i])+','+'\n')
        pbcFile.write('*Nset, nset=TopNode_' +
                      str(Top[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Top[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
        #pbcFile.write('** Constraint: FrontNode_'+str(Front[i])+' <---> RearNode_'+str(Rear[i])+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('TopNode_'  + str(Top[i])+ ', 1, 1.'+'\n')
        pbcFile.write('BottomNode_' + str(Bottom[i])+', 1, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1, 1.'+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('TopNode_'  + str(Top[i])+ ', 2, 1.'+'\n')
        pbcFile.write('BottomNode_' + str(Bottom[i])+', 2, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2, 1.'+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('TopNode_'  + str(Top[i])+ ', 3, 1.'+'\n')
        pbcFile.write('BottomNode_' + str(Bottom[i])+', 3, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3, 1.'+'\n')
        # 建立这两个 nset 的约束
pbcFile.write('**\n')
pbcFile.write('** ************ Bottom-Top constraints ends ************'+'\n')
pbcFile.write('**\n')


# ## 1-3

# In[16]:


# 
#
# Right 和 Left 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ Right-Left constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(Right) != len(Left):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(Right)):
        # print(i)
        # 建立节点的 nset
        pbcFile.write('*Nset, nset=RightNode_' +
                      str(Right[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Right[i])+','+'\n')
        pbcFile.write('*Nset, nset=LeftNode_' +
                      str(Left[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(Left[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
        #pbcFile.write('** Constraint: FrontNode_'+str(Front[i])+' <---> RearNode_'+str(Rear[i])+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RightNode_'  + str(Right[i])+ ', 1, 1.'+'\n')
        pbcFile.write('LeftNode_' + str(Left[i])+', 1, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1, 1.'+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RightNode_'  + str(Right[i])+ ', 2, 1.'+'\n')
        pbcFile.write('LeftNode_' + str(Left[i])+', 2, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2, 1.'+'\n')
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('RightNode_'  + str(Right[i])+ ', 3, 1.'+'\n')
        pbcFile.write('LeftNode_' + str(Left[i])+', 3, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3, 1.'+'\n')
        # 建立这两个 nset 的约束
pbcFile.write('**\n')
pbcFile.write('** ************ Bottom-Top constraints ends ************'+'\n')
pbcFile.write('**\n')


# # 第二步：写 edge nodeset 的 nset 和 约束 

# ## 2-1

# In[17]:


# 
#
# X-Y plane 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ X-Y plane constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(T2) != len(T4):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(T2)):
        # print(i)
        # 建立节点的 T2, T4
        pbcFile.write('*Nset, nset=T2_Node_' +
                      str(T2[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(T2[i])+','+'\n')
        pbcFile.write('*Nset, nset=T4_Node_' +
                      str(T4[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(T4[i])+','+'\n')
        #
        # 建立节点的 B2, B4
        pbcFile.write('*Nset, nset=B2_Node_' +
                      str(B2[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(B2[i])+','+'\n')
        pbcFile.write('*Nset, nset=B4_Node_' +
                      str(B4[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(B4[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
#       T2  T4
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T2_Node_'  + str(T2[i])+ ', 1, 1.'+'\n')
        pbcFile.write('T4_Node_' + str(T4[i])+', 1, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T2_Node_'  + str(T2[i])+ ', 2, 1.'+'\n')
        pbcFile.write('T4_Node_' + str(T4[i])+', 2, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T2_Node_'  + str(T2[i])+ ', 3, 1.'+'\n')
        pbcFile.write('T4_Node_' + str(T4[i])+', 3, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       B2  B4
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B2_Node_'  + str(B2[i])+ ', 1, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 1, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B2_Node_'  + str(B2[i])+ ', 2, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 2, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B2_Node_'  + str(B2[i])+ ', 3, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 3, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       T4  B4
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T4_Node_'  + str(T4[i])+ ', 1, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 1, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T4_Node_'  + str(T4[i])+ ', 2, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 2, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T4_Node_'  + str(T4[i])+ ', 3, 1.'+'\n')
        pbcFile.write('B4_Node_' + str(B4[i])+', 3, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')

pbcFile.write('**\n')
pbcFile.write('** ************ X-Y plane constraints ends ************'+'\n')
pbcFile.write('**\n')


# ## 2-2

# In[18]:


# 
#
# Y-Z plane 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ Y-Z plane constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(T3) != len(T1):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(T3)):
        # print(i)
        # 建立节点的 T1, T3
        pbcFile.write('*Nset, nset=T1_Node_' +
                      str(T1[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(T1[i])+','+'\n')
        pbcFile.write('*Nset, nset=T3_Node_' +
                      str(T3[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(T3[i])+','+'\n')
        #
        # 建立节点的 B1, B3
        pbcFile.write('*Nset, nset=B1_Node_' +
                      str(B1[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(B1[i])+','+'\n')
        pbcFile.write('*Nset, nset=B3_Node_' +
                      str(B3[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(B3[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
#       T3  T1
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T3_Node_'  + str(T3[i])+ ', 1, 1.'+'\n')
        pbcFile.write('T1_Node_' + str(T1[i])+', 1, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T3_Node_'  + str(T3[i])+ ', 2, 1.'+'\n')
        pbcFile.write('T1_Node_' + str(T1[i])+', 2, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T3_Node_'  + str(T3[i])+ ', 3, 1.'+'\n')
        pbcFile.write('T1_Node_' + str(T1[i])+', 3, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       B3  B1
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B3_Node_'  + str(B3[i])+ ', 1, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 1, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B3_Node_'  + str(B3[i])+ ', 2, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 2, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('B3_Node_'  + str(B3[i])+ ', 3, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 3, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       T1  B1
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T1_Node_'  + str(T1[i])+ ', 1, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 1, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T1_Node_'  + str(T1[i])+ ', 2, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 2, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('T1_Node_'  + str(T1[i])+ ', 3, 1.'+'\n')
        pbcFile.write('B1_Node_' + str(B1[i])+', 3, -1.'+'\n')
        pbcFile.write('V4_Node_'   + str(V4[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')

pbcFile.write('**\n')
pbcFile.write('** ************ Y-Z plane constraints ends ************'+'\n')
pbcFile.write('**\n')


# ## 2-3

# In[19]:


# 
#
# Y-Z plane 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ X-Z plane constraints starts ************'+'\n')
pbcFile.write('**\n')
if len(M3) != len(M4):
    print('Front node set length not equal to Rear node set length!!!!!')
    sys.exit()
else:
    for i in range(len(M3)):
        # print(i)
        # 建立节点的 M1, M2
        pbcFile.write('*Nset, nset=M1_Node_' +
                      str(M1[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(M1[i])+','+'\n')
        pbcFile.write('*Nset, nset=M2_Node_' +
                      str(M2[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(M2[i])+','+'\n')
        #
        # 建立节点的 M3, M4
        pbcFile.write('*Nset, nset=M3_Node_' +
                      str(M3[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(M3[i])+','+'\n')
        pbcFile.write('*Nset, nset=M4_Node_' +
                      str(M4[i])+', instance=Part-1-1'+'\n')
        pbcFile.write(str(M4[i])+','+'\n')
# ** Constraint: eq_x_pbc_pbc_x_node_0
# *Equation
# 4
# pbc_pbc_x_node_0_master, 1, 1.
# pbc_pbc_x_node_0_slave, 1, -1.
# pbc_pbc_x_node_1_master, 1, -1.
# pbc_pbc_x_node_1_slave, 1, 1.
#       M3  M4
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M3_Node_'  + str(M3[i])+ ', 1, 1.'+'\n')
        pbcFile.write('M4_Node_' + str(M4[i])+', 1, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M3_Node_'  + str(M3[i])+ ', 2, 1.'+'\n')
        pbcFile.write('M4_Node_' + str(M4[i])+', 2, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M3_Node_'  + str(M3[i])+ ', 3, 1.'+'\n')
        pbcFile.write('M4_Node_' + str(M4[i])+', 3, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       M2  M1
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M2_Node_'  + str(M2[i])+ ', 1, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 1, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M2_Node_'  + str(M2[i])+ ', 2, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 2, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M2_Node_'  + str(M2[i])+ ', 3, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 3, -1.'+'\n')
        pbcFile.write('V2_Node_'   + str(V2[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')
#       M4 M1
        # u_x
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M4_Node_'  + str(M4[i])+ ', 1, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 1, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 1, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 1,  1.'+'\n')
        # u_y
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M4_Node_'  + str(M4[i])+ ', 2, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 2, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 2, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 2,  1.'+'\n')
        # u_z
        pbcFile.write('*Equation'+'\n')
        pbcFile.write('4'+'\n')
        pbcFile.write('M4_Node_'  + str(M4[i])+ ', 3, 1.'+'\n')
        pbcFile.write('M1_Node_' + str(M1[i])+', 3, -1.'+'\n')
        pbcFile.write('H1_Node_'   + str(H1[0])+   ', 3, -1.'+'\n')
        pbcFile.write('V1_Node_'   + str(V1[0])+   ', 3,  1.'+'\n')

pbcFile.write('**\n')
pbcFile.write('** ************ X-Z plane constraints ends ************'+'\n')
pbcFile.write('**\n')


# # 第三步：写 vertex 的 nset 和约束

# ## 3-1

# In[20]:


#
#
# Y-Z plane 的 nset 和 约束
#
#
pbcFile.write('**\n')
pbcFile.write('** ************ Corner nodes constraints starts ************'+'\n')
pbcFile.write('**\n')

#      H3   V3
# u_x
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H3_Node_' + str(H3[0]) + ', 1, 1.'+'\n')
pbcFile.write('V3_Node_' + str(V3[0])+', 1, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 1, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 1,  1.'+'\n')
# u_y
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H3_Node_' + str(H3[0]) + ', 2, 1.'+'\n')
pbcFile.write('V3_Node_' + str(V3[0])+', 2, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 2, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 2,  1.'+'\n')
# u_z
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H3_Node_' + str(H3[0]) + ', 3, 1.'+'\n')
pbcFile.write('V3_Node_' + str(V3[0])+', 3, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 3, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 3,  1.'+'\n')



#      H2   V2
# u_x
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H2_Node_' + str(H2[0]) + ', 1, 1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0])+', 1, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 1, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 1,  1.'+'\n')
# u_y
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H2_Node_' + str(H2[0]) + ', 2, 1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0])+', 2, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 2, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 2,  1.'+'\n')
# u_z
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H2_Node_' + str(H2[0]) + ', 3, 1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0])+', 3, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 3, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 3,  1.'+'\n')


#      H4   V4
# u_x
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H4_Node_' + str(H4[0]) + ', 1, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 1, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 1, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 1,  1.'+'\n')
# u_y
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H4_Node_' + str(H4[0]) + ', 2, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 2, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 2, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 2,  1.'+'\n')
# u_z
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('H4_Node_' + str(H4[0]) + ', 3, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 3, -1.'+'\n')
pbcFile.write('H1_Node_' + str(H1[0]) + ', 3, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 3,  1.'+'\n')


#      V3   V4
# u_x
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('V3_Node_' + str(V3[0]) + ', 1, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 1, -1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0]) + ', 1, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 1,  1.'+'\n')
# u_y
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('V3_Node_' + str(V3[0]) + ', 2, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 2, -1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0]) + ', 2, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 2,  1.'+'\n')
# u_z
pbcFile.write('*Equation'+'\n')
pbcFile.write('4'+'\n')
pbcFile.write('V3_Node_' + str(V3[0]) + ', 3, 1.'+'\n')
pbcFile.write('V4_Node_' + str(V4[0])+', 3, -1.'+'\n')
pbcFile.write('V2_Node_' + str(V2[0]) + ', 3, -1.'+'\n')
pbcFile.write('V1_Node_' + str(V1[0]) + ', 3,  1.'+'\n')

pbcFile.write('**\n')
pbcFile.write('** ************  Corner nodes constraints ends ************'+'\n')
pbcFile.write('**\n')


# In[21]:


pbcFile.close()

