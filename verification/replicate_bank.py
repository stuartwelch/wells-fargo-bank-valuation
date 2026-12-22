"""Independent replication: reads inputs only, rebuilds the valuation in plain Python, compares with the workbook."""
import openpyxl,statistics as st,os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","workbooks")
L=lambda f:openpyxl.load_workbook(os.path.join(d,f),data_only=True)
# --- WFC excess return
b=L('WFC_Bank_Valuation.xlsx');B=b['Case Bank'];C=b['Case Inputs']
tb=B['H5'].value;ke=.0486+(0.67*.92+.33)*.0462
print('WFC ke',round(ke,6),B['C5'].value,'TBVPS',tb)
def bank(r1,rL,g,N,mid=1):
    bk=tb;pv=tb
    for t in range(1,4000):
        r=r1+(rL-r1)*min(1,(t-1)/(N-1));pv+=(r-ke)*bk/(1+ke)**(t-.5*mid);bk*=1+g
    return pv
S=b['Scenarios']
for row,n in((4,'Bear'),(5,'Base'),(6,'Bull')):
    print('  ',n,round(bank(B[f'D{row}'].value,B[f'E{row}'].value,B[f'F{row}'].value,B[f'G{row}'].value,C['B42'].value),4),round(B[f'B{row}'].value,4))
