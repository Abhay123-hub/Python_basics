"""" Here we will discuss the write mode
there are two write mode first is simple write 'w'
and another is append mode 'a'
if you use 'w' mode on any file then it will overwrite on the tyext of that file
previous text will get deleted and new text will be there in the file
but for append 'a' mode new text will get printed at end of old text 
it will not overwrite
if file does not exist and you apply any write mode then that file will get printed

        """
f = open("demo.txt",'w')
f.write("Data Science is the Future ")
f.close()

f = open("demo.txt",'a')
f.write("\nNow we are living in the world of generative AI")
f.close()

f = open("file1.txt",'a')
f.write("AI Engineering with Langchain and Langgraph")
f.close()