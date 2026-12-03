T={complex(i,j)for i,r in enumerate(open('03.txt'))for j,c in enumerate(r)if c=='#'}
S=[z.real==w.real for z in T for w in T-{z}if{z-(w-z)*1j,w-(w-z)*1j}<T]
print(sum(S)//2,len(S)//4)