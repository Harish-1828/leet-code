class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        top=-1
        for i in s:
            if top==-1:
                st.append(i)
                top+=1
            elif ord(st[top])+1==ord(i) or ord(i)+1==ord(st[top]):
                st.pop()
                top-=1
            elif (st[top]=='a' and i=='z') or (st[top]=='z' and i=='a'):
                st.pop()
                top-=1
            else:
                st.append(i)
                top+=1
        return ''.join(st)




        
            

