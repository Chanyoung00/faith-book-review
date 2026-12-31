# 화면을 나눠 찍은 책 쪽을 한 장으로 잇기: python3 stitch.py 결과.jpg 그림1 그림2 [그림3 …]  (위에서 아래 순서)
import cv2,numpy as np,sys
def join(a,b):
    H=a.shape[0]; best=(0,)
    for y0 in (40,120,200):                       # 아래 그림의 위쪽 띠 세 곳을 위 그림에서 찾아 가장 잘 맞는 곳을 고름
        t=b[y0:y0+140]; r=cv2.matchTemplate(a[max(0,H-900):],t,cv2.TM_CCOEFF_NORMED); _,v,_,(x,y)=cv2.minMaxLoc(r)
        if v>best[0]: best=(v,x,y+max(0,H-900)-y0,y0)
    v,x,off,_=best; print('일치',round(v,4),'가로 어긋남',x,'겹친 줄',H-off)
    lo,hi=12,H-off-12                             # 겹친 부분 가운데 잉크가 가장 적은 줄(글자 사이)에서 잇기
    g=cv2.cvtColor(b[lo:hi],cv2.COLOR_BGR2GRAY).astype(float); ink=(g<110).sum(1); ink=np.convolve(ink,np.ones(7)/7,'same')
    c=lo+int(np.argmin(ink+np.abs(np.arange(len(ink))-len(ink)/2)*0.002)); print('이은 자리의 잉크',ink[c-lo])
    return np.vstack([a[:off+c],b[c:]])
if __name__=='__main__':
    ims=[cv2.imread(f)[:-4] for f in sys.argv[2:]]; out=ims[0]
    for b in ims[1:]: out=join(out,b)
    print(out.shape); cv2.imwrite(sys.argv[1],out,[cv2.IMWRITE_JPEG_QUALITY,95])
