#!/usr/bin/env python3
"""Night Shift Operator: retro-futuristic mission patch.

Pure standard library. Draws the patch at 2x and box-downsamples to a
1024x1024 PNG at /output/entry.png (deterministic, no network, no fonts:
lettering is stroked from the glyph table below).
"""
import math, os, struct, zlib

SS = 2
W = 1024

NAVY=(7,20,43); NAVY2=(11,29,58); CREAM=(244,233,208); ORANGE=(255,110,26)
TEAL=(46,196,182); MUSTARD=(255,197,61); RED=(230,57,70); INK=(10,16,32)

# stroke glyphs, unit box x:0..0.72 y:0..1 (top..bottom), list of polylines
G={
'A':[[(0,1),(.36,0),(.72,1)],[(.14,.66),(.58,.66)]],
'B':[[(0,0),(0,1)],[(0,0),(.42,0),(.6,.16),(.6,.34),(.42,.5),(0,.5)],[(0,.5),(.46,.5),(.64,.66),(.64,.84),(.46,1),(0,1)]],
'C':[[(.68,.18),(.44,0),(.16,.08),(0,.34),(0,.66),(.16,.92),(.44,1),(.68,.82)]],
'D':[[(0,0),(0,1)],[(0,0),(.38,0),(.66,.28),(.66,.72),(.38,1),(0,1)]],
'E':[[(.66,0),(0,0),(0,1),(.66,1)],[(0,.5),(.52,.5)]],
'F':[[(.66,0),(0,0),(0,1)],[(0,.5),(.5,.5)]],
'G':[[(.68,.2),(.44,0),(.16,.08),(0,.34),(0,.66),(.16,.92),(.44,1),(.68,.84),(.68,.58),(.42,.58)]],
'H':[[(0,0),(0,1)],[(.72,0),(.72,1)],[(0,.5),(.72,.5)]],
'I':[[(.36,0),(.36,1)],[(.1,0),(.62,0)],[(.1,1),(.62,1)]],
'J':[[(.66,0),(.66,.78),(.44,1),(.14,.94),(0,.74)]],
'K':[[(0,0),(0,1)],[(.66,0),(0,.52)],[(.2,.38),(.68,1)]],
'L':[[(0,0),(0,1),(.66,1)]],
'M':[[(0,1),(0,0),(.36,.55),(.72,0),(.72,1)]],
'N':[[(0,1),(0,0),(.72,1),(.72,0)]],
'O':[[(.18,0),(.54,0),(.72,.24),(.72,.76),(.54,1),(.18,1),(0,.76),(0,.24),(.18,0)]],
'P':[[(0,1),(0,0),(.46,0),(.68,.2),(.68,.42),(.46,.58),(0,.58)]],
'Q':[[(.18,0),(.54,0),(.72,.24),(.72,.76),(.54,1),(.18,1),(0,.76),(0,.24),(.18,0)],[(.42,.72),(.74,1.02)]],
'R':[[(0,1),(0,0),(.46,0),(.68,.2),(.68,.42),(.46,.58),(0,.58)],[(.38,.58),(.7,1)]],
'S':[[(.66,.16),(.42,0),(.14,.08),(0,.28),(.14,.48),(.56,.58),(.7,.74),(.56,.94),(.24,1),(0,.86)]],
'T':[[(0,0),(.72,0)],[(.36,0),(.36,1)]],
'U':[[(0,0),(0,.72),(.18,1),(.54,1),(.72,.72),(.72,0)]],
'V':[[(0,0),(.36,1),(.72,0)]],
'W':[[(0,0),(.16,1),(.36,.4),(.56,1),(.72,0)]],
'X':[[(0,0),(.72,1)],[(.72,0),(0,1)]],
'Y':[[(0,0),(.36,.48),(.72,0)],[(.36,.48),(.36,1)]],
'Z':[[(0,0),(.72,0),(0,1),(.72,1)]],
'0':[[(.18,0),(.54,0),(.72,.24),(.72,.76),(.54,1),(.18,1),(0,.76),(0,.24),(.18,0)]],
'1':[[(.14,.22),(.42,0),(.42,1)],[(.12,1),(.68,1)]],
'2':[[(.06,.2),(.3,0),(.58,.06),(.68,.3),(.5,.58),(0,1),(.7,1)]],
'3':[[(.06,.14),(.36,0),(.6,.14),(.6,.36),(.38,.5)],[(.38,.5),(.62,.6),(.62,.86),(.36,1),(.06,.86)]],
'4':[[(.5,1),(.5,0),(0,.68),(.72,.68)]],
'5':[[(.66,0),(.08,0),(.06,.44),(.4,.36),(.66,.52),(.66,.82),(.4,1),(.08,.88)]],
'6':[[(.62,.14),(.34,0),(.08,.3),(0,.7),(.18,.96),(.5,1),(.7,.8),(.7,.58),(.48,.44),(.12,.52)]],
'7':[[(0,0),(.7,0),(.34,1)]],
'8':[[(.36,.5),(.14,.38),(.14,.14),(.36,0),(.58,.14),(.58,.38),(.36,.5),(.12,.64),(.12,.88),(.36,1),(.6,.88),(.6,.64),(.36,.5)]],
'9':[[(.1,.86),(.38,1),(.64,.7),(.72,.3),(.54,.04),(.22,0),(.02,.2),(.02,.42),(.24,.56),(.6,.48)]],
':':[],'.':[],'-':[[(.08,.5),(.64,.5)]],'/':[[(.62,0),(.1,1)]],
' ':[],
}

class Canvas:
    def __init__(self):
        self.n=W*SS
        self.buf=bytearray(self.n*self.n*3)
    def fill_bg(self,c):
        row=bytes(c)*self.n
        for y in range(self.n):
            self.buf[y*self.n*3:(y+1)*self.n*3]=row
    def span(self,y,x0,x1,c):
        x0=int(round(x0*SS)); x1=int(round(x1*SS))
        x0=max(0,x0); x1=min(self.n-1,x1)
        if x1<x0: return
        row=bytes(c)*(x1-x0+1)
        for yy in range(int(round(y*SS)),int(round(y*SS))+SS):
            if 0<=yy<self.n:
                o=(yy*self.n+x0)*3
                self.buf[o:o+len(row)]=row
    def rect(self,x0,y0,x1,y1,c):
        for y in range(int(y0),int(y1)+1): self.span(y,x0,x1,c)
    def circle(self,cx,cy,r,c):
        y0=int(cy-r); y1=int(cy+r)
        for y in range(y0,y1+1):
            dy=y-cy
            if abs(dy)>r: continue
            dx=math.sqrt(r*r-dy*dy)
            self.span(y,cx-dx,cx+dx,c)
    def ring(self,cx,cy,r_out,r_in,c):
        for y in range(int(cy-r_out),int(cy+r_out)+1):
            dy=y-cy
            if abs(dy)>r_out: continue
            dxo=math.sqrt(r_out*r_out-dy*dy)
            if abs(dy)<r_in:
                dxi=math.sqrt(r_in*r_in-dy*dy)
                self.span(y,cx-dxo,cx-dxi,c); self.span(y,cx+dxi,cx+dxo,c)
            else:
                self.span(y,cx-dxo,cx+dxo,c)
    def poly(self,pts,c):
        ys=[p[1] for p in pts]; y0=int(min(ys)); y1=int(max(ys))
        n=len(pts)
        for y in range(y0,y1+1):
            xs=[]
            for i in range(n):
                x1,y1p=pts[i]; x2,y2p=pts[(i+1)%n]
                if (y1p<=y<y2p) or (y2p<=y<y1p):
                    xs.append(x1+(y-y1p)*(x2-x1)/(y2p-y1p))
            xs.sort()
            for i in range(0,len(xs)-1,2):
                self.span(y,xs[i],xs[i+1],c)
    def line(self,x1,y1,x2,y2,w,c):
        r=w/2; d=math.hypot(x2-x1,y2-y1); steps=max(1,int(d/max(2.0,r*0.6)))
        for i in range(steps+1):
            t=i/steps
            self.circle(x1+(x2-x1)*t,y1+(y2-y1)*t,r,c)
    def polyline(self,pts,w,c):
        for i in range(len(pts)-1):
            self.line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],w,c)
    def arc(self,cx,cy,r,a0,a1,w,c):
        steps=max(8,int(abs(a1-a0)*r/6))
        prev=None
        for i in range(steps+1):
            a=a0+(a1-a0)*i/steps
            p=(cx+r*math.cos(a),cy+r*math.sin(a))
            if prev: self.line(prev[0],prev[1],p[0],p[1],w,c)
            prev=p
    def rrect(self,x0,y0,x1,y1,r,c):
        self.rect(x0+r,y0,x1-r,y1,c); self.rect(x0,y0+r,x1,y1-r,c)
        for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]:
            self.circle(cx,cy,r,c)
    def star(self,cx,cy,r,c,rot=-math.pi/2):
        pts=[]
        for i in range(10):
            rr=r if i%2==0 else r*0.42
            a=rot+i*math.pi/5
            pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
        self.poly(pts,c)
    def sparkle(self,cx,cy,r,c):
        self.poly([(cx,cy-r),(cx+r*0.18,cy-r*0.18),(cx+r,cy),(cx+r*0.18,cy+r*0.18),
                   (cx,cy+r),(cx-r*0.18,cy+r*0.18),(cx-r,cy),(cx-r*0.18,cy-r*0.18)],c)
    def glyph(self,ch,tx,ty,size,w,c,rot=0.0):
        # tx,ty = glyph origin (top-left in local), rot rotates around origin
        if ch==':':
            for fy in (0.28,0.72):
                lx,ly=0.36*size,fy*size
                x=tx+lx*math.cos(rot)-ly*math.sin(rot); y=ty+lx*math.sin(rot)+ly*math.cos(rot)
                self.circle(x,y,w*0.62,c)
            return
        if ch=='.':
            lx,ly=0.36*size,0.95*size
            x=tx+lx*math.cos(rot)-ly*math.sin(rot); y=ty+lx*math.sin(rot)+ly*math.cos(rot)
            self.circle(x,y,w*0.62,c); return
        for stroke in G.get(ch,[]):
            pts=[]
            for gx,gy in stroke:
                lx,ly=gx*size,gy*size
                pts.append((tx+lx*math.cos(rot)-ly*math.sin(rot),
                            ty+lx*math.sin(rot)+ly*math.cos(rot)))
            if len(pts)==1: self.circle(pts[0][0],pts[0][1],w/2,c)
            else: self.polyline(pts,w,c)
    def text_width(self,s,size,spacing=0.30):
        return len(s)*size*(0.72+spacing)-size*spacing if s else 0
    def text(self,s,cx,cy,size,w,c,spacing=0.30):
        tw=self.text_width(s,size,spacing); x=cx-tw/2; y=cy-size/2
        for ch in s:
            self.glyph(ch,x,y,size,w,c)
            x+=size*(0.72+spacing)
    def arc_text(self,s,cx,cy,r,size,w,c,top=True,spacing=0.34):
        # angular step per char
        step=(size*(0.72+spacing))/r
        total=step*len(s)-size*spacing/r
        for i,ch in enumerate(s):
            if top:
                a=-math.pi/2-total/2+step*i+step/2
                rot=a+math.pi/2
            else:
                a=math.pi/2+total/2-step*i-step/2
                rot=a-math.pi/2
            # glyph center on circle; origin = center - R*(0.36,0.5)*size
            gx,gy=cx+r*math.cos(a),cy+r*math.sin(a)
            ox=gx-(0.36*size*math.cos(rot)-0.5*size*math.sin(rot))
            oy=gy-(0.36*size*math.sin(rot)+0.5*size*math.cos(rot))
            self.glyph(ch,ox,oy,size,w,c,rot)
    def save(self,path):
        n=self.n; out=bytearray(W*W*3); buf=self.buf
        for y in range(W):
            r0=(2*y)*n*3; r1=(2*y+1)*n*3; o=y*W*3
            for x in range(W):
                i0=r0+x*6; i1=r1+x*6; j=o+x*3
                out[j]=(buf[i0]+buf[i0+3]+buf[i1]+buf[i1+3])//4
                out[j+1]=(buf[i0+1]+buf[i0+4]+buf[i1+1]+buf[i1+4])//4
                out[j+2]=(buf[i0+2]+buf[i0+5]+buf[i1+2]+buf[i1+5])//4
        raw=b''.join(b'\x00'+bytes(out[y*W*3:(y+1)*W*3]) for y in range(W))
        def chunk(t,d):
            return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
        png=(b'\x89PNG\r\n\x1a\n'
             +chunk(b'IHDR',struct.pack('>IIBBBBB',W,W,8,2,0,0,0))
             +chunk(b'IDAT',zlib.compress(raw,9))
             +chunk(b'IEND',b''))
        with open(path,'wb') as f: f.write(png)
        return len(png)

def stars(cv,pts):
    for x,y,r in pts: cv.sparkle(x,y,r,CREAM)

def robot_head(cv,cx,cy,s):
    """s = head half-width scale unit (~170)."""
    # antenna
    cv.line(cx,cy-1.28*s,cx,cy-1.62*s,0.09*s,CREAM)
    cv.star(cx,cy-1.78*s,0.30*s,MUSTARD)
    # head dome: circle top + rect
    cv.circle(cx,cy-0.30*s,1.02*s,CREAM)
    cv.rrect(cx-1.02*s,cy-0.30*s,cx+1.02*s,cy+0.95*s,0.34*s,CREAM)
    # ear caps (over the dome edge so they read at patch size)
    cv.rrect(cx-1.28*s,cy-0.24*s,cx-0.92*s,cy+0.40*s,0.15*s,ORANGE)
    cv.rrect(cx+0.92*s,cy-0.24*s,cx+1.28*s,cy+0.40*s,0.15*s,ORANGE)
    cv.circle(cx-1.10*s,cy+0.08*s,0.09*s,NAVY)
    cv.circle(cx+1.10*s,cy+0.08*s,0.09*s,NAVY)
    # dome stripe
    cv.arc(cx,cy-0.30*s,0.86*s,math.pi*1.15,math.pi*1.85,0.10*s,TEAL)
    # visor
    cv.rrect(cx-0.80*s,cy-0.52*s,cx+0.80*s,cy+0.34*s,0.38*s,NAVY)
    # eyes
    cv.circle(cx-0.36*s,cy-0.10*s,0.16*s,MUSTARD)
    cv.circle(cx+0.36*s,cy-0.10*s,0.16*s,MUSTARD)
    cv.circle(cx-0.36*s,cy-0.10*s,0.07*s,NAVY)
    cv.circle(cx+0.36*s,cy-0.10*s,0.07*s,NAVY)
    cv.circle(cx-0.41*s,cy-0.16*s,0.035*s,CREAM)
    cv.circle(cx+0.31*s,cy-0.16*s,0.035*s,CREAM)
    # mouth grille
    for i in range(-2,3):
        cv.line(cx+i*0.16*s,cy+0.56*s,cx+i*0.16*s,cy+0.76*s,0.07*s,NAVY)
    # cheeks
    cv.circle(cx-0.68*s,cy+0.58*s,0.11*s,ORANGE)
    cv.circle(cx+0.68*s,cy+0.58*s,0.11*s,ORANGE)


def draw(path):
    cv = Canvas()
    cv.fill_bg(NAVY)
    stars(cv, [(70, 90, 14), (950, 80, 16), (60, 940, 15), (960, 930, 14),
               (140, 180, 9), (890, 190, 9)])
    # Cream mission-patch band with arc lettering.
    cv.circle(512, 512, 498, CREAM)
    cv.ring(512, 512, 498, 486, ORANGE)
    cv.circle(512, 512, 368, NAVY2)
    cv.ring(512, 512, 368, 354, ORANGE)
    cv.arc_text("NIGHT SHIFT", 512, 512, 428, 74, 17, NAVY, top=True)
    cv.arc_text("OPERATOR", 512, 512, 428, 74, 17, NAVY, top=False)
    cv.star(86, 512, 30, ORANGE)
    cv.star(938, 512, 30, ORANGE)
    # Inner night sky and the big orange moon disc behind the operator.
    stars(cv, [(300, 300, 13), (720, 290, 15), (250, 470, 10),
               (775, 460, 11), (640, 225, 9), (385, 230, 9)])
    cv.circle(512, 470, 238, ORANGE)
    cv.ring(512, 470, 238, 224, MUSTARD)
    # Tilted orbit ring with a small satellite, passing behind the head.
    pts = []
    for i in range(81):
        t = i / 80 * 2 * math.pi
        ex, ey = 330 * math.cos(t), 118 * math.sin(t)
        rot = -0.32
        pts.append((512 + ex * math.cos(rot) - ey * math.sin(rot),
                    512 + ex * math.sin(rot) + ey * math.cos(rot)))
    cv.polyline(pts + [pts[0]], 13, TEAL)
    cv.circle(pts[8][0], pts[8][1], 24, CREAM)
    cv.circle(pts[8][0], pts[8][1], 11, RED)
    robot_head(cv, 512, 505, 150)
    # Uniform torso: rounded shoulders, cream collar V, chest star,
    # crescent + AI chest marks so "autonomous AI" reads without words.
    cv.rrect(352, 652, 672, 784, 44, TEAL)
    cv.poly([(456, 652), (568, 652), (512, 732)], CREAM)
    cv.star(512, 686, 24, ORANGE)
    cv.circle(408, 724, 22, CREAM)
    cv.circle(418, 716, 19, TEAL)
    cv.text("AI", 618, 726, 38, 9, NAVY, spacing=0.20)
    cv.line(372, 760, 652, 760, 8, NAVY)
    # 03:00 shift clock pill.
    cv.rrect(407, 792, 617, 858, 33, ORANGE)
    cv.rrect(415, 800, 609, 850, 25, NAVY)
    cv.text("03:00", 512, 826, 42, 9, MUSTARD, spacing=0.22)
    return cv.save(path)


def main():
    out = "/output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    draw(out)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
