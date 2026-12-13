import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk, messagebox
from datetime import date, datetime
from decimal import Decimal
import csv
from tkinter import filedialog
try:
    import pyodbc
except ImportError:
    pyodbc = None

NAVY='#ffffff'; NAV='#ffedb3'; ORANGE='#ef6c00'; PEACH='#fff3d8'; BG='#fffcf4'; WHITE='#ffffff'; INK='#513515'; MUTED='#806b52'; BORDER='#e9d5b2'; RED='#c0392b'; ACCENT='#b64e00'; BUTTON='#c85b00'; GOLD='#f9a825'; CORAL='#f28b16'; TEAL='#e9a11b'; BLUE='#ef6c00'; PURPLE='#d98b12'; DETAIL_ACCENTS=[ORANGE,GOLD,'#ffd54f']; METRIC_COLORS={'YOLCU':('#fff0d3','#c85b00'),'AKILLI_KART':('#fff2c4','#b97800'),'HAT':('#ffe9d2','#c85b00'),'DURAK':('#fff0d3','#c17c00'),'ARAC':('#fff2c4','#b97800'),'BINIS_HAREKETI':('#ffe9d2','#c85b00')}
FONT='Segoe UI'
LABELS={'YOLCU':'Yolcular','YOLCU_TELEFON':'Yolcu telefonları','KARTTIPI':'Kart tipleri','AKILLI_KART':'Akıllı kartlar','BOLGE':'Bölgeler','DURAK':'Duraklar','HAT':'Hatlar','HAT_DURAK':'Hat / durak eşleşmeleri','ARAC_TARIFE':'Araç tarifeleri','ARAC':'Araçlar','YUKLEME_KANALI':'Yükleme kanalları','BAKIYE_YUKLEME':'Bakiye yüklemeleri','BINIS_HAREKETI':'Biniş hareketleri','TARIFE_ARSIV':'Tarife arşivi','GECICI_ARIZA_KAYIT':'Arıza kayıtları'}
GROUPS=[('YOLCU VE KART',['YOLCU','YOLCU_TELEFON','AKILLI_KART','KARTTIPI']),('ULAŞIM AĞI',['HAT','DURAK','BOLGE','HAT_DURAK','ARAC','ARAC_TARIFE']),('FİNANS VE GEÇİŞ',['BAKIYE_YUKLEME','YUKLEME_KANALI','BINIS_HAREKETI']),('ARŞİV VE BAKIM',['TARIFE_ARSIV','GECICI_ARIZA_KAYIT'])]
READONLY={'BAKIYE_YUKLEME','BINIS_HAREKETI','TARIFE_ARSIV','SYSDIAGRAMS'}

def qi(s): return '['+str(s).replace(']',']]')+']'
def qtable(t): return qi(t[0])+'.'+qi(t[1])
def pretty(s): return LABELS.get(s.upper(),s.replace('_',' ').title())
def display(x): return '' if x is None else str(x)
def label(parent,text,size=11,color=INK,bg=BG,bold=False): return tk.Label(parent,text=text,font=(FONT,size,'bold' if bold else 'normal'),fg=color,bg=bg,anchor='w')
def rounded(c,x1,y1,x2,y2,r,**kw):
    r=min(r,(x2-x1)/2,(y2-y1)/2)
    points=[x1+r,y1,x2-r,y1,x2,y1,x2,y1+r,x2,y2-r,x2,y2,x2-r,y2,x1+r,y2,x1,y2,x1,y2-r,x1,y1+r,x1,y1]
    return c.create_polygon(points,smooth=True,splinesteps=20,**kw)

def button(parent,text,cmd,primary=True):
    font=tkfont.Font(family=FONT,size=10,weight='bold'); base=BUTTON if primary else WHITE
    c=tk.Canvas(parent,width=font.measure(text)+28,height=36,bg=parent.cget('bg'),highlightthickness=0,bd=0,cursor='hand2',takefocus=True)
    state={'hover':False,'focus':False}
    def draw(e=None):
        c.delete('all'); w=max(2,c.winfo_width()); h=max(2,c.winfo_height())
        fill=('#b84e00' if primary else '#fff0d3') if state['hover'] else base
        rounded(c,1,1,w-1,h-1,9,fill=fill,outline=ACCENT if state['focus'] else BORDER,width=1)
        c.create_text(w/2,h/2,text=text,font=font,fill=WHITE if primary else INK)
    def change(key,val): state[key]=val;draw()
    c.bind('<Configure>',draw);c.bind('<Enter>',lambda e:change('hover',True));c.bind('<Leave>',lambda e:change('hover',False));c.bind('<FocusIn>',lambda e:change('focus',True));c.bind('<FocusOut>',lambda e:change('focus',False));c.bind('<Button-1>',lambda e:cmd());c.bind('<Return>',lambda e:cmd());c.bind('<space>',lambda e:cmd());return c

def metric_icon(parent,key):
    c=tk.Canvas(parent,width=34,height=34,bg=WHITE,highlightthickness=0); icon_bg,k=METRIC_COLORS.get(key,('#fff0d3',ACCENT));rounded(c,1,1,33,33,9,fill=icon_bg,outline='')
    if key=='YOLCU':
        c.create_oval(13,6,21,14,outline=k,width=2);c.create_arc(8,14,26,29,start=0,extent=180,style='arc',outline=k,width=2)
    elif key=='AKILLI_KART':
        c.create_rectangle(7,9,27,25,outline=k,width=2);c.create_line(7,14,27,14,fill=k,width=2);c.create_line(10,21,16,21,fill=k,width=2)
    elif key=='HAT':
        c.create_line(8,24,17,10,26,22,fill=k,width=2);[c.create_oval(x-3,y-3,x+3,y+3,fill=WHITE,outline=k,width=2) for x,y in [(8,24),(17,10),(26,22)]]
    elif key=='DURAK':
        c.create_oval(10,6,24,21,outline=k,width=2);c.create_oval(15,11,19,15,fill=k,outline='');c.create_line(11,18,17,28,23,18,fill=k,width=2)
    elif key=='ARAC':
        c.create_rectangle(8,7,26,25,outline=k,width=2);c.create_line(8,17,26,17,fill=k,width=2);c.create_oval(10,24,14,28,fill=k,outline='');c.create_oval(20,24,24,28,fill=k,outline='')
    else:
        c.create_line(7,12,26,12,20,6,fill=k,width=2);c.create_line(27,22,8,22,14,28,fill=k,width=2)
    return c

class App(tk.Tk):
    def __init__(self):
        super().__init__(); self.title('Şehir360 | Akıllı Ulaşım Yönetim Sistemi'); self.geometry('1360x860'); self.minsize(1050,690); self.configure(bg=BG)
        self.conn=None; self.tables=[]; self.current=None; self.rows=[]; self.cols=[]; self.pk=[]; self.status=tk.StringVar(value='Bağlantı bekleniyor'); self.server=tk.StringVar(value=r'localhost\SQLEXPRESS'); self.database=tk.StringVar(value='SehirIciUlasimDB')
        style=ttk.Style(self); style.theme_use('clam'); style.configure('Treeview',background=WHITE,fieldbackground=WHITE,foreground=INK,rowheight=34,font=(FONT,10),borderwidth=0); style.configure('Treeview.Heading',background=BLUE,foreground='#2e1b09',font=(FONT,10,'bold'),relief='flat',padding=8); style.map('Treeview',background=[('selected','#ffedb3')],foreground=[('selected',INK)]); style.map('Treeview.Heading',background=[('active','#d85f00')],foreground=[('active','#2e1b09')]); style.configure('TCombobox',padding=5); style.configure('TEntry',padding=5); style.configure('Vertical.TScrollbar',background='#f4bf60',troughcolor='#fff6e4',bordercolor='#fff6e4',arrowcolor=ACCENT); style.configure('Horizontal.TScrollbar',background='#f4bf60',troughcolor='#fff6e4',arrowcolor=ACCENT)
        self.build(); self.protocol('WM_DELETE_WINDOW',self.close); self.after(150,self.connect)
    def build(self):
        side=tk.Frame(self,bg=NAVY,width=220); side.pack(side='left',fill='y'); side.pack_propagate(False)
        brand=tk.Frame(side,bg=NAVY,padx=19,pady=10); brand.pack(fill='x'); label(brand,'Şehir360',23,ACCENT,NAVY,True).pack(anchor='w'); label(brand,'AKILLI ULAŞIM SİSTEMİ',9,ACCENT,NAVY,True).pack(anchor='w',pady=(4,0))
        navarea=tk.Frame(side,bg=NAVY);navarea.pack(fill='both',expand=True)
        self.navcanvas=tk.Canvas(navarea,bg=NAVY,highlightthickness=0,yscrollincrement=22)
        self.navcanvas.pack(side='left',fill='both',expand=True);self.navcanvas.wheel_scroll=True
        self.nav=tk.Frame(self.navcanvas,bg=NAVY); win=self.navcanvas.create_window((0,0),window=self.nav,anchor='nw'); self.nav.bind('<Configure>',lambda e:self.navcanvas.configure(scrollregion=self.navcanvas.bbox('all'))); self.navcanvas.bind('<Configure>',lambda e:self.navcanvas.itemconfigure(win,width=e.width));self.bind_all('<MouseWheel>',self.wheel,add='+')

        foot=tk.Frame(side,bg=NAVY,padx=15,pady=8); foot.pack(fill='x'); label(foot,'●  SQL SERVER',10,'#287b52',NAVY,True).pack(anchor='w'); tk.Label(foot,textvariable=self.status,bg=NAVY,fg=INK,font=(FONT,9),wraplength=210,justify='left').pack(anchor='w',pady=4); button(foot,'Bağlantı ayarları',self.settings,False).pack(fill='x')
        right=tk.Frame(self,bg=BG); right.pack(side='left',fill='both',expand=True)
        top=tk.Frame(right,bg=WHITE,padx=24,pady=14); top.pack(fill='x'); label(top,'ULAŞIM YÖNETİM MERKEZİ',11,ACCENT,WHITE,True).pack(side='left'); self.clock=label(top,'',10,MUTED,WHITE); self.clock.pack(side='right'); self.tick()
        self.body=tk.Frame(right,bg=BG,padx=20,pady=16); self.body.pack(fill='both',expand=True); self.build_nav(); self.home()
    def wheel(self,e):
        w=e.widget
        step=-int(e.delta/120)*2 if e.delta else 0
        while w is not None:
            if getattr(w,'wheel_scroll',False) and w.winfo_exists():
                start,end=w.yview()
                if (step<0 and start>0) or (step>0 and end<1):
                    w.yview_scroll(step,'units');return 'break'
            w=getattr(w,'master',None)
    def mark_nav(self,key):
        for k,b in getattr(self,'navbuttons',{}).items():
            if b.winfo_exists(): b.configure(bg=NAV if k==key else NAVY,fg=ACCENT if k==key else INK,font=(FONT,10,'bold' if k==key else 'normal'))
        self.navkey=key
    def tick(self): self.clock.configure(text=datetime.now().strftime('%d.%m.%Y  •  %H:%M')); self.after(15000,self.tick)
    def navitem(self,name,cmd,key):
        b=tk.Button(self.nav,text='  '+name,anchor='w',command=cmd,bg=NAVY,fg=INK,activebackground=NAV,activeforeground=ACCENT,bd=0,highlightthickness=0,relief='flat',font=(FONT,10),padx=10,pady=1,cursor='hand2'); b.pack(fill='x',padx=5,pady=0);self.navbuttons[key]=b
        b.bind('<Enter>',lambda e:b.configure(bg=NAV)); b.bind('<Leave>',lambda e:b.configure(bg=NAV if getattr(self,'navkey',None)==key else NAVY));return b
    def build_nav(self):
        for w in self.nav.winfo_children(): w.destroy()
        self.navbuttons={};self.navitem('⌂  Genel bakış',self.home,'home'); self.navitem('▥  Raporlar',self.reports,'reports')
        used=set()
        for heading,names in GROUPS:
            matched=[t for n in names for t in self.tables if t[1].upper()==n]
            if not matched: continue
            label(self.nav,heading,9,ACCENT,NAVY,True).pack(fill='x',padx=15,pady=(5,1))
            for t in matched: self.navitem(pretty(t[1]),lambda t=t:self.table_page(t),t); used.add(t)
        other=[t for t in self.tables if t not in used]
        if other:
            label(self.nav,'DİĞER TABLOLAR',9,ACCENT,NAVY,True).pack(fill='x',padx=15,pady=(5,1))
            for t in other:self.navitem(pretty(t[1]),lambda t=t:self.table_page(t),t)
        self.mark_nav('home')
    def settings(self):
        w=tk.Toplevel(self); w.title('SQL Server bağlantısı'); w.configure(bg=WHITE); w.geometry('470x285'); w.transient(self); w.grab_set(); p=tk.Frame(w,bg=WHITE,padx=24,pady=20); p.pack(fill='both',expand=True)
        label(p,'Bağlantı ayarları',20,INK,WHITE,True).pack(anchor='w'); label(p,'Sunucu adı',10,MUTED,WHITE).pack(anchor='w',pady=(15,3)); ttk.Entry(p,textvariable=self.server).pack(fill='x'); label(p,'Veritabanı adı',10,MUTED,WHITE).pack(anchor='w',pady=(12,3)); ttk.Entry(p,textvariable=self.database).pack(fill='x'); label(p,'Windows kimlik doğrulaması kullanılır.',9,MUTED,WHITE).pack(anchor='w',pady=10); button(p,'Bağlan',lambda:(w.destroy(),self.connect())).pack(anchor='e')
    def connect(self):
        if pyodbc is None: messagebox.showerror('Eksik paket','Komut isteminde: py -m pip install pyodbc'); return
        drivers=[d for d in pyodbc.drivers() if 'SQL Server' in d]; preferred=next((d for d in ['ODBC Driver 18 for SQL Server','ODBC Driver 17 for SQL Server','SQL Server'] if d in drivers),None)
        if not preferred: messagebox.showerror('ODBC sürücüsü','Microsoft ODBC Driver 18 for SQL Server kurulmalıdır.'); return
        try:
            new=pyodbc.connect('DRIVER={'+preferred+'};SERVER='+self.server.get()+';DATABASE='+self.database.get()+';Trusted_Connection=yes;TrustServerCertificate=yes;',timeout=5,autocommit=False)
            cur=new.cursor(); ts=[tuple(r) for r in cur.execute("SELECT s.name,t.name FROM sys.tables t JOIN sys.schemas s ON s.schema_id=t.schema_id WHERE t.is_ms_shipped=0 AND t.name<>N'sysdiagrams' ORDER BY s.name,t.name").fetchall()]; new.commit()
            if self.conn:self.conn.close()
            self.conn=new; self.tables=ts; self.status.set('Bağlı  •  '+self.database.get()); self.build_nav(); self.home()
        except Exception as e: messagebox.showerror('Bağlantı hatası',str(e)); self.status.set('Bağlantı kurulamadı'); self.home()
    def query(self,sql,params=()):
        cur=self.conn.cursor(); cur.execute(sql,params); result=cur.fetchall(); self.conn.commit(); return result
    def clear(self):
        for w in self.body.winfo_children():w.destroy()
    def heading(self,title,sub):
        label(self.body,title,27,INK,BG,True).pack(anchor='w'); label(self.body,sub,11,MUTED).pack(anchor='w',pady=(3,18))
    def counts(self):
        result={}
        for t in self.tables:
            try: result[t]=int(self.query('SELECT COUNT_BIG(*) FROM '+qtable(t))[0][0])
            except Exception: self.conn.rollback(); result[t]=None
        return result
    def lookup(self,name):
        return next((t for t in self.tables if t[1].upper()==name),None)
    def require_columns(self,t,names):
        if not t: return False
        actual={str(r[0]).lower() for r in self.query("SELECT c.name FROM sys.columns c JOIN sys.tables t ON t.object_id=c.object_id JOIN sys.schemas s ON s.schema_id=t.schema_id WHERE s.name=? AND t.name=?",t)}
        return all(n.lower() in actual for n in names)
    def go(self,key,create=False):
        t=self.lookup(key)
        if t:
            self.table_page(t)
            if create:self.editor(False)
    def home(self):
        self.current=None; self.clear();self.mark_nav('home')
        if not self.conn:
            self.heading('Genel Bakış','Şehrin ulaşım ağı, tek bir ekranda.');label(self.body,'Başlamak için SQL Server bağlantısını kurun.',12,MUTED).pack(anchor='w'); button(self.body,'Bağlantı ayarları',self.settings).pack(anchor='w',pady=10); return
        canvas=tk.Canvas(self.body,bg=BG,highlightthickness=0,yscrollincrement=20);self.dashcanvas=canvas
        canvas.pack(side='left',fill='both',expand=True);canvas.wheel_scroll=True
        content=tk.Frame(canvas,bg=BG);win=canvas.create_window((0,0),window=content,anchor='nw');content.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')));canvas.bind('<Configure>',lambda e:canvas.itemconfigure(win,width=e.width))
        header=tk.Frame(content,bg=BG);header.pack(fill='x',pady=(0,10)); left=tk.Frame(header,bg=BG);left.pack(side='left');label(left,'Genel Bakış',25,INK,BG,True).pack(anchor='w');label(left,'Şehrin ulaşım ağı, tek bir ekranda.',10,MUTED).pack(anchor='w');button(header,'↻  Yenile',self.home,False).pack(side='right',padx=4)
        counts=self.counts(); grid=tk.Frame(content,bg=BG); grid.pack(fill='x'); metrics=[('YOLCU','Toplam Yolcu'),('AKILLI_KART','Akıllı Kart'),('HAT','Ulaşım Hattı'),('DURAK','Toplam Durak'),('ARAC','Araçlar'),('BINIS_HAREKETI','Biniş Hareketi')]
        for i,(key,caption) in enumerate(metrics):
            t=self.lookup(key); val=counts.get(t); c=tk.Frame(grid,bg=WHITE,highlightbackground=BORDER,highlightthickness=1,padx=10,pady=7); c.grid(row=0,column=i,sticky='nsew',padx=3); grid.columnconfigure(i,weight=1,uniform='metric'); metric_icon(c,key).pack(anchor='w'); label(c,caption,9,MUTED,WHITE,True).pack(anchor='w'); label(c,'—' if val is None else f'{val:,}'.replace(',','.'),23,METRIC_COLORS.get(key,('',ACCENT))[1],WHITE,True).pack(anchor='w')
            if t:
                for w in [c,*c.winfo_children()]:w.bind('<Button-1>',lambda e,t=t:self.table_page(t));w.configure(cursor='hand2')
        bar=tk.Frame(content,bg=BG);bar.pack(fill='x',pady=(13,4))
        label(bar,'Hızlı İşlemler',12,INK,BG,True).pack(side='left',padx=(3,7))
        for i,(key,caption,create) in enumerate([('YOLCU','+ Yeni Yolcu',True),('AKILLI_KART','+ Yeni Kart',True),('BAKIYE_YUKLEME','Bakiye Kayıtları',False)]):
            if self.lookup(key):button(bar,caption,lambda k=key,c=create:self.go(k,c),i==0).pack(side='left',fill='x',expand=True,padx=3)
        button(bar,'Raporları Gör',self.reports,False).pack(side='left',fill='x',expand=True,padx=3)
        charts=tk.Frame(content,bg=BG,height=240); charts.pack(fill='x',pady=(8,10));charts.grid_propagate(False); charts.columnconfigure(0,weight=3,uniform='charts'); charts.columnconfigure(1,weight=3,uniform='charts'); charts.columnconfigure(2,weight=2,uniform='charts'); charts.rowconfigure(0,weight=1)
        def panel(i,title):
            p=tk.Frame(charts,bg=WHITE,padx=11,pady=10,highlightbackground=BORDER,highlightthickness=1);p.grid(row=0,column=i,sticky='nsew',padx=3);label(p,title,13,INK,WHITE,True).pack(anchor='w');return p
        network=panel(0,'Ulaşım Ağı');label(network,'Hat ve durak sırası • Şematik',9,MUTED,WHITE).pack(anchor='w',pady=(0,6));self.network_panel(network)
        weekly=panel(1,'Haftalık Binişler');self.week_panel(weekly)
        kinds=panel(2,'Ulaşım Türleri');label(kinds,'Hat sayısına göre dağılım',9,MUTED,WHITE).pack(anchor='w');self.transport_panel(kinds)
        recent=tk.Frame(content,bg=WHITE,padx=12,pady=9,highlightbackground=BORDER,highlightthickness=1);recent.pack(fill='x',padx=3,pady=(0,6));self.recent_panel(recent)
    def transport_panel(self,panel):
        t=self.lookup('HAT')
        try:
            if not self.require_columns(t,['UlasimTuru']):raise ValueError('Ulaşım türü alanı yok.')
            rows=self.query('SELECT UlasimTuru,COUNT_BIG(*) FROM '+qtable(t)+' GROUP BY UlasimTuru ORDER BY UlasimTuru');data=[(str(k) if k is not None else 'Belirtilmemiş',int(v)) for k,v in rows];total=sum(v for _,v in data)
            if not total:label(panel,'Kayıtlı hat yok.',10,MUTED,WHITE).pack(anchor='w');return
            canvas=tk.Canvas(panel,bg=WHITE,highlightthickness=0,height=155);canvas.pack(fill='both',expand=True)
            colors=[ORANGE,GOLD,'#ffd54f','#c85b00','#e9a11b','#ffbe72']
            tr={'otobus':'Otobüs','metrobus':'Metrobüs','metro':'Metro','vapur':'Vapur'}
            def draw(e=None):
                canvas.delete('all');w=max(100,canvas.winfo_width());h=max(100,canvas.winfo_height());r=min(46,w*.27,h*.29);cx=w/2;cy=r+4;start=90
                if len(data)==1:canvas.create_oval(cx-r,cy-r,cx+r,cy+r,fill=colors[0],outline='')
                else:
                    for i,(k,v) in enumerate(data):
                        extent=v/total*360;canvas.create_arc(cx-r,cy-r,cx+r,cy+r,start=start,extent=extent,fill=colors[i%len(colors)],outline=WHITE,width=1);start+=extent
                canvas.create_oval(cx-r*.61,cy-r*.61,cx+r*.61,cy+r*.61,fill=WHITE,outline='');canvas.create_text(cx,cy-3,text=str(total),fill=INK,font=(FONT,15,'bold'));canvas.create_text(cx,cy+12,text='hat',fill=MUTED,font=(FONT,8))
                for i,(k,v) in enumerate(data):
                    col=i%2;row=i//2;x=5+col*w/2;y=cy+r+13+row*18
                    canvas.create_oval(x,y-4,x+8,y+4,fill=colors[i%len(colors)],outline='');canvas.create_text(x+12,y,text=f'{tr.get(k.lower(),k)} · {v}',anchor='w',font=(FONT,8),fill=INK)
            canvas.bind('<Configure>',draw);draw()
        except Exception:self.conn.rollback();label(panel,'Tür dağılımı okunamadı.',10,MUTED,WHITE).pack(anchor='w')
    def recent_panel(self,panel):
        head=tk.Frame(panel,bg=WHITE);head.pack(fill='x');label(head,'Son İşlemler',13,INK,WHITE,True).pack(side='left');label(head,'Biniş ve bakiye yükleme kayıtları',9,MUTED,WHITE).pack(side='right')
        rows=[];failed=False
        for key,dt,amount,caption in [('BINIS_HAREKETI','BinisZamani','KesilenTutar','Biniş'),('BAKIYE_YUKLEME','YuklemeZamani','YuklenenTutar','Bakiye yükleme')]:
            t=self.lookup(key)
            try:
                if not self.require_columns(t,[dt,amount]):failed=True;continue
                for stamp,val in self.query('SELECT TOP (5) '+qi(dt)+','+qi(amount)+' FROM '+qtable(t)+' WHERE '+qi(dt)+' IS NOT NULL ORDER BY '+qi(dt)+' DESC'):
                    rows.append((stamp,caption,val))
            except Exception:self.conn.rollback();failed=True
        tree=ttk.Treeview(panel,columns=('type','date','amount'),show='headings',height=min(5,max(2,len(rows))),style='Recent.Treeview');tree.pack(fill='x',pady=(5,0));style=ttk.Style(self);style.configure('Recent.Treeview',rowheight=23,font=(FONT,9));style.configure('Recent.Treeview.Heading',font=(FONT,9,'bold'),background=BLUE,foreground='#2e1b09',padding=4)
        for key,caption,w in [('type','İşlem',160),('date','Tarih / saat',180),('amount','Tutar (TL)',100)]:tree.heading(key,text=caption,anchor='center');tree.column(key,width=w,anchor='center')
        tree.tag_configure('alt',background='#fffcf4')
        for i,(stamp,caption,val) in enumerate(sorted(rows,key=lambda r:str(r[0]),reverse=True)[:5]):
            text=stamp.strftime('%d.%m.%Y %H:%M') if hasattr(stamp,'strftime') else str(stamp)
            money='—' if val is None else f'{val:.2f}'.replace('.',',')
            tree.insert('','end',values=(caption,text,money),tags=('alt',) if i%2 else ())
        if failed or not rows:label(panel,'Bazı kayıtlar okunamadı.' if failed else 'Henüz işlem kaydı yok.',9,MUTED,WHITE).pack(anchor='w')
    def network_panel(self,panel):
        h=self.lookup('HAT'); d=self.lookup('DURAK'); hd=self.lookup('HAT_DURAK')
        try:
            if not (self.require_columns(h,['HatID','HatAdi']) and self.require_columns(d,['DurakID','DurakAdi']) and self.require_columns(hd,['HatID','DurakID','SiraNo'])):raise ValueError('Hat/durak alanları bulunamadı.')
            routes=self.query('SELECT HatID, HatAdi FROM '+qtable(h)+' ORDER BY HatAdi,HatID')
            if not routes:label(panel,'Kayıtlı hat yok.',10,MUTED,WHITE).pack(anchor='w');return
            combo=ttk.Combobox(panel,state='readonly',values=[f'{r[1]} ({r[0]})' for r in routes]);combo.pack(fill='x');combo.current(0)
            area=tk.Frame(panel,bg=WHITE);area.pack(fill='both',expand=True,pady=6); canvas=tk.Canvas(area,bg=WHITE,highlightthickness=0); canvas.pack(side='left',fill='both',expand=True);canvas.wheel_scroll=True
            summary=label(panel,'',9,ACCENT,WHITE,True);summary.pack(anchor='w',before=area,pady=(4,0));stops=[]
            def draw(e=None):
                canvas.delete('all'); width=max(150,canvas.winfo_width()); height=max(canvas.winfo_height(),len(stops)*39+24);canvas.configure(scrollregion=(0,0,width,height))
                if not stops:canvas.create_text(12,20,text='Bu hatta kayıtlı durak yok.',anchor='w',fill=MUTED,font=(FONT,10));return
                if len(stops)>1:canvas.create_line(22,21,22,21+(len(stops)-1)*39,fill=ORANGE,width=4)
                for i,(seq,name) in enumerate(stops):
                    y=21+i*39;canvas.create_oval(15,y-7,29,y+7,fill=WHITE,outline=ORANGE,width=3);canvas.create_text(42,y,text=f'{seq}. {name}',anchor='w',width=max(90,width-55),fill=INK,font=(FONT,10))
            def load(e=None):
                try:
                    stops[:]=self.query('SELECT hd.SiraNo,d.DurakAdi FROM '+qtable(hd)+' hd JOIN '+qtable(d)+' d ON d.DurakID=hd.DurakID WHERE hd.HatID=? ORDER BY hd.SiraNo,hd.DurakID',(routes[combo.current()][0],));summary.configure(text=f'{len(stops)} kayıtlı durak');canvas.yview_moveto(0);draw()
                except Exception as ex:self.conn.rollback();canvas.delete('all');canvas.create_text(10,15,text='Duraklar okunamadı: '+str(ex),anchor='nw',width=250,fill=MUTED)
            combo.bind('<<ComboboxSelected>>',load);canvas.bind('<Configure>',draw);load()
        except Exception as ex:
            self.conn.rollback(); error=label(panel,'Ulaşım ağı okunamadı: '+str(ex),10,MUTED,WHITE);error.configure(wraplength=300);error.pack(anchor='w');label(panel,'Hat ve durak tablolarını kontrol edin.',10,MUTED,WHITE).pack(anchor='w')
    def week_panel(self,panel):
        t=self.lookup('BINIS_HAREKETI')
        try:
            if not self.require_columns(t,['BinisZamani']):raise ValueError('Biniş zamanı alanı bulunamadı.')
            latest=self.query('SELECT MAX(CAST(BinisZamani AS date)) FROM '+qtable(t))[0][0]
            if latest is None:label(panel,'Henüz biniş kaydı yok.',10,MUTED,WHITE).pack(anchor='w');return
            from datetime import timedelta
            days=[latest-timedelta(days=6-i) for i in range(7)]; rows=self.query('SELECT CAST(BinisZamani AS date),COUNT_BIG(*) FROM '+qtable(t)+' WHERE BinisZamani>=? AND BinisZamani<? GROUP BY CAST(BinisZamani AS date)',(days[0],latest+timedelta(days=1))); vals=dict(rows); data=[int(vals.get(day,0)) for day in days]
            label(panel,days[0].strftime('%d.%m.%Y')+' – '+latest.strftime('%d.%m.%Y'),9,MUTED,WHITE).pack(anchor='w',pady=(0,4));label(panel,'Son kayıt tarihine göre • Tüm biniş kayıtları',8,MUTED,WHITE).pack(anchor='w')
            canvas=tk.Canvas(panel,bg=WHITE,highlightthickness=0);canvas.pack(fill='both',expand=True,pady=5)
            def draw(e=None):
                canvas.delete('all'); w=max(160,canvas.winfo_width());h=max(95,canvas.winfo_height()); base=h-28;top=20;step=(w-14)/7; peak=max(data+[1]);
                for j in range(4):
                    y=base-(base-top)*j/3;canvas.create_line(4,y,w-4,y,fill=BORDER,dash=(2,4))
                for i,v in enumerate(data):
                    x=7+step*(i+.5); bh=(base-top)*v/peak; bw=min(29,step*.61);canvas.create_rectangle(x-bw/2,base-bh,x+bw/2,base,fill=ORANGE if v==peak else '#f9a825',outline='');canvas.create_text(x,max(9,base-bh-8),text=str(v),font=(FONT,8),fill=INK);canvas.create_text(x,base+13,text=days[i].strftime('%d.%m'),font=(FONT,8),fill=MUTED)
            canvas.bind('<Configure>',draw);draw()
        except Exception as ex:self.conn.rollback();label(panel,'Biniş verileri okunamadı.',10,MUTED,WHITE).pack(anchor='w')
    def metadata(self,t):
        rows=self.query('''SELECT c.name,ty.name,c.is_nullable,c.is_identity,c.is_computed,c.default_object_id,c.max_length,c.precision,c.scale FROM sys.columns c JOIN sys.types ty ON c.user_type_id=ty.user_type_id JOIN sys.tables tb ON tb.object_id=c.object_id JOIN sys.schemas s ON s.schema_id=tb.schema_id WHERE s.name=? AND tb.name=? ORDER BY c.column_id''',t)
        self.cols=[dict(zip(['name','type','nullable','identity','computed','default','length','precision','scale'],r)) for r in rows]
        self.pk=[r[0] for r in self.query('''SELECT c.name FROM sys.indexes i JOIN sys.index_columns ic ON i.object_id=ic.object_id AND i.index_id=ic.index_id JOIN sys.columns c ON c.object_id=ic.object_id AND c.column_id=ic.column_id JOIN sys.tables t ON t.object_id=i.object_id JOIN sys.schemas s ON s.schema_id=t.schema_id WHERE i.is_primary_key=1 AND s.name=? AND t.name=? ORDER BY ic.key_ordinal''',t)]
    def foreign_keys(self,t):
        rows=self.query("""SELECT pc.name,rs.name,rt.name,rc.name FROM sys.foreign_key_columns f JOIN sys.foreign_keys k ON k.object_id=f.constraint_object_id JOIN sys.tables pt ON pt.object_id=f.parent_object_id JOIN sys.schemas ps ON ps.schema_id=pt.schema_id JOIN sys.columns pc ON pc.object_id=pt.object_id AND pc.column_id=f.parent_column_id JOIN sys.tables rt ON rt.object_id=f.referenced_object_id JOIN sys.schemas rs ON rs.schema_id=rt.schema_id JOIN sys.columns rc ON rc.object_id=rt.object_id AND rc.column_id=f.referenced_column_id WHERE ps.name=? AND pt.name=? AND k.is_disabled=0 AND (SELECT COUNT(*) FROM sys.foreign_key_columns x WHERE x.constraint_object_id=k.object_id)=1""",t)
        return {r[0]:((r[1],r[2]),r[3]) for r in rows}
    def table_page(self,t):
        self.current=t; self.clear(); self.mark_nav(t)
        self.heading(pretty(t[1]),('Salt okunur kayıtlar' if t[1].upper() in READONLY else 'Veri yönetimi')+'  /  '+t[0]+'.'+t[1])
        try:self.metadata(t)
        except Exception as e: self.conn.rollback(); messagebox.showerror('Hata',str(e)); return
        controls=tk.Frame(self.body,bg=BG); controls.pack(fill='x',pady=(0,12)); self.search=tk.StringVar(); entry=ttk.Entry(controls,textvariable=self.search,width=27); entry.pack(side='left',ipady=3); entry.bind('<Return>',lambda e:self.load_rows()); button(controls,'Ara',self.load_rows,False).pack(side='left',padx=5); button(controls,'Yenile',lambda:(self.search.set(''),self.load_rows()),False).pack(side='left')
        if t[1].upper() not in READONLY:
            button(controls,'+ Yeni kayıt',lambda:self.editor(False)).pack(side='right'); button(controls,'Düzenle',lambda:self.editor(True),False).pack(side='right',padx=5); button(controls,'Sil',self.delete,False).pack(side='right')
        # Natural-height records and details, without visible scrollbars.
        canvas=tk.Canvas(self.body,bg=BG,highlightthickness=0,yscrollincrement=20);canvas.pack(fill='both',expand=True);canvas.wheel_scroll=True
        content=tk.Frame(canvas,bg=BG);win=canvas.create_window((0,0),window=content,anchor='nw');content.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')));canvas.bind('<Configure>',lambda e:canvas.itemconfigure(win,width=e.width))
        panel=tk.Frame(content,bg=WHITE,highlightbackground=BORDER,highlightthickness=1);panel.pack(fill='x')
        names=[c['name'] for c in self.cols];self.tree=ttk.Treeview(panel,columns=names,show='headings',selectmode='browse',height=1);self.tree.pack(fill='x')
        for n in names:self.tree.heading(n,text=n,anchor='center');self.tree.column(n,width=110,minwidth=25,stretch=False,anchor='center')
        self.tree.tag_configure('alt',background='#fffcf4');self.tree.bind('<Double-1>',lambda e:self.editor(True));self.tree.bind('<<TreeviewSelect>>',lambda e:self.show_detail());self.tree.bind('<Configure>',lambda e:self.fit_columns())
        bottom=tk.Frame(content,bg=BG);bottom.pack(fill='x',pady=(8,12));self.rowlabel=label(bottom,'',10,MUTED);self.rowlabel.pack(side='left');button(bottom,'CSV dışa aktar',self.export,False).pack(side='right');self.pagebar=tk.Frame(bottom,bg=BG);self.pagebar.pack(side='right',padx=12)
        button(self.pagebar,'‹ Önceki',lambda:self.change_page(-1),False).pack(side='left');self.pagelabel=label(self.pagebar,'',10,ACCENT,BG,True);self.pagelabel.pack(side='left',padx=8);button(self.pagebar,'Sonraki ›',lambda:self.change_page(1),False).pack(side='left')
        self.detailpanel=tk.Frame(content,bg='#fff3d8',padx=14,pady=12,highlightbackground=BORDER,highlightthickness=1);self.detailpanel.pack(fill='x');label(self.detailpanel,'Seçili Kayıt Özeti',14,INK,'#fff3d8',True).pack(anchor='w');label(self.detailpanel,'Tablodaki bir kaydı seçerek tüm alanlarını görüntüleyin.',9,MUTED,'#fff3d8').pack(anchor='w',pady=(2,8));self.detailgrid=tk.Frame(self.detailpanel,bg='#fff3d8');self.detailgrid.pack(fill='x')
        for i in range(3): self.detailgrid.columnconfigure(i,weight=1,uniform='detail')
        self.page=0;self.page_size=6;self.column_widths={};self.load_rows()
    def fit_columns(self):
        if not self.current or not self.tree.winfo_exists():return
        names=[c['name'] for c in self.cols]
        if not names:return
        available=self.tree.winfo_width()-4
        if available<100:return
        widths=[self.column_widths.get(n,110) for n in names];total=sum(widths)
        # Distribute the available width proportionally; full values remain in details.
        minimum=min(70,max(25,available//len(names)))
        extra=max(0,available-minimum*len(names));assigned=[minimum+int(extra*w/total) for w in widths]
        assigned[-1]+=max(0,available-sum(assigned))
        for n,width in zip(names,assigned):self.tree.column(n,width=width,minwidth=25,stretch=False,anchor='center')
    def load_rows(self):
        try:
            names=[c['name'] for c in self.cols]; text=self.search.get().strip(); sql='SELECT TOP (1000) '+','.join(map(qi,names))+' FROM '+qtable(self.current); params=[]
            if text:
                searchable=[c['name'] for c in self.cols if c['type'] not in ('image','binary','varbinary','timestamp','rowversion','geography','geometry','hierarchyid')]
                if searchable: sql+=' WHERE '+' OR '.join('TRY_CONVERT(nvarchar(max),'+qi(n)+') LIKE ?' for n in searchable); params=['%'+text+'%']*len(searchable)
            if self.pk: sql+=' ORDER BY '+','.join(map(qi,self.pk))
            self.rows=self.query(sql,params);self.page=0
            f=tkfont.Font(family=FONT,size=10)
            self.column_widths={n:min(540,max([95,f.measure(n)+36]+[f.measure(display(r[j])[:150])+24 for r in self.rows])) for j,n in enumerate(names)}
            self.render_page();self.fit_columns()
        except Exception as e: self.conn.rollback(); messagebox.showerror('Sorgu hatası',str(e))
    def change_page(self,step):
        pages=max(1,(len(self.rows)+self.page_size-1)//self.page_size)
        self.page=max(0,min(pages-1,self.page+step));self.render_page()
    def render_page(self):
        self.tree.delete(*self.tree.get_children());start=self.page*self.page_size;stop=min(len(self.rows),start+self.page_size)
        for i in range(start,stop):self.tree.insert('','end',iid=str(i),values=[display(x) for x in self.rows[i]],tags=('alt',) if i%2 else ())
        self.tree.configure(height=max(1,stop-start));pages=max(1,(len(self.rows)+self.page_size-1)//self.page_size)
        self.rowlabel.configure(text=(f'{start+1}–{stop} / {len(self.rows)} kayıt' if self.rows else 'Kayıt bulunamadı')+'  •  En fazla 1.000 kayıt')
        self.pagelabel.configure(text=f'{self.page+1} / {pages}')
        if pages>1:self.pagebar.pack(side='right',padx=12)
        else:self.pagebar.pack_forget()
        if self.rows:self.tree.selection_set(str(start));self.tree.focus(str(start))
        self.show_detail()
    def show_detail(self):
        if not self.current or not self.detailgrid.winfo_exists():return
        for w in self.detailgrid.winfo_children():w.destroy()
        ids=self.tree.selection()
        if not ids:
            label(self.detailgrid,'Görüntülenecek kayıt yok.',10,MUTED,PEACH).grid(row=0,column=0,sticky='w');return
        idx=int(ids[0])
        if idx>=len(self.rows):return
        cols_per_row=3
        for i,(col,val) in enumerate(zip(self.cols,self.rows[idx])):
            outer=tk.Frame(self.detailgrid,bg=DETAIL_ACCENTS[i%len(DETAIL_ACCENTS)],highlightbackground=BORDER,highlightthickness=1)
            outer.grid(row=i//cols_per_row,column=i%cols_per_row,sticky='nsew',padx=5,pady=5)
            topbar=tk.Frame(outer,bg=DETAIL_ACCENTS[i%len(DETAIL_ACCENTS)],height=5)
            topbar.pack(fill='x')
            inner=tk.Frame(outer,bg=WHITE,padx=12,pady=10)
            inner.pack(fill='both',expand=True)
            label(inner,col['name'],9,INK,WHITE,True).pack(fill='x',anchor='w')
            value=label(inner,'—' if val is None else display(val),12,INK,WHITE)
            value.configure(justify='left',wraplength=340)
            value.pack(fill='x',pady=(6,0),anchor='w')
            inner.bind('<Configure>',lambda e,v=value:v.configure(wraplength=max(120,e.width-24)))
    def selected(self):
        ids=self.tree.selection()
        if not ids:messagebox.showinfo('Kayıt seçin','Önce tablodan bir kayıt seçin.'); return None
        return dict(zip([c['name'] for c in self.cols],self.rows[int(ids[0])]))
    def editor(self,edit):
        if self.current[1].upper() in READONLY:return
        try: fks=self.foreign_keys(self.current)
        except Exception:self.conn.rollback();fks={}
        old=self.selected() if edit else None
        if edit and old is None:return
        if edit and not self.pk:messagebox.showwarning('İşlem engellendi','Birincil anahtar bulunamadı.');return
        t=self.current
        w=tk.Toplevel(self); w.title('Kayıt düzenle' if edit else 'Yeni kayıt'); w.configure(bg=BG); w.transient(self); w.grab_set()
        ww=min(850,w.winfo_screenwidth()-60); hh=min(650,w.winfo_screenheight()-100)
        w.geometry(f'{ww}x{hh}+{max(0,(w.winfo_screenwidth()-ww)//2)}+{max(0,(w.winfo_screenheight()-hh)//2)}'); w.minsize(min(620,ww),min(420,hh))
        header=tk.Frame(w,bg=BUTTON,padx=24,pady=17);header.pack(fill='x')
        label(header,'ŞEHİR360  /  '+pretty(t[1]).upper(),9,WHITE,BUTTON,True).pack(anchor='w')
        label(header,'Kayıt düzenle' if edit else 'Yeni kayıt',23,WHITE,BUTTON,True).pack(anchor='w',pady=(4,0))
        p=tk.Frame(w,bg=BG,padx=20,pady=12);p.pack(fill='both',expand=True)
        footer=tk.Frame(p,bg=BG);footer.pack(side='bottom',fill='x',pady=(10,0))
        label(footer,'* Zorunlu alan   •   Tarih: YYYY-AA-GG',9,MUTED,BG).pack(side='left')
        info=tk.Frame(p,bg=PEACH,padx=12,pady=9);info.pack(fill='x',pady=(0,10))
        label(info,'Kayıt bilgileri',12,ACCENT,PEACH,True).pack(anchor='w')
        label(info,'Bilgileri girin ve kaydedin. İsteğe bağlı alanlar boş bırakılabilir.',9,INK,PEACH).pack(anchor='w')
        area=tk.Frame(p,bg=WHITE,highlightbackground=BORDER,highlightthickness=1);area.pack(fill='both',expand=True)
        canvas=tk.Canvas(area,bg=WHITE,highlightthickness=0,yscrollincrement=22);canvas.pack(fill='both',expand=True);canvas.wheel_scroll=True
        form=tk.Frame(canvas,bg=WHITE,padx=12,pady=8);win=canvas.create_window((0,0),window=form,anchor='nw')
        form.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')));canvas.bind('<Configure>',lambda e:canvas.itemconfigure(win,width=e.width))
        for i in range(2):form.columnconfigure(i,weight=1,uniform='form')
        style=ttk.Style(w);style.configure('Record.TEntry',padding=7,fieldbackground=WHITE,bordercolor=BORDER,lightcolor=BORDER,darkcolor=BORDER);style.configure('Record.TCombobox',padding=7,fieldbackground=WHITE,background=PEACH,bordercolor=BORDER,lightcolor=BORDER,darkcolor=BORDER,arrowcolor=ACCENT);style.map('Record.TCombobox',fieldbackground=[('readonly',WHITE)],foreground=[('readonly',INK)],selectbackground=[('readonly',WHITE)],selectforeground=[('readonly',INK)])
        fields=[]; widgets=[]
        titles={'KartNo':'Kart numarası','YolcuID':'Yolcu ID','KartTipiID':'Kart tipi ID','AbonmanBitisTarihi':'Abonman bitiş tarihi','VerilisTarihi':'Veriliş tarihi','Durum':'Durum','BlokeNedeni':'Bloke nedeni','SonKullanmaTarihi':'Son kullanma tarihi','TCKimlikNo':'TC kimlik numarası','AdSoyad':'Ad soyad','DogumTarihi':'Doğum tarihi','KayitTarihi':'Kayıt tarihi','HatKodu':'Hat kodu','HatAdi':'Hat adı','UlasimTuru':'Ulaşım türü','Yon':'Yön','AktifMi':'Aktif mi?','IlkSeferSaati':'İlk sefer saati','SonSeferSaati':'Son sefer saati','CalismaGunleri':'Çalışma günleri','DurakAdi':'Durak adı','DurakKodu':'Durak kodu','DurakTipi':'Durak tipi','BolgeID':'Bölge ID'}
        for c in self.cols:
            n=c['name'];typ=c['type']
            if c['identity'] or c['computed'] or typ in ('timestamp','rowversion','binary','varbinary','image','geography','geometry','hierarchyid') or (edit and n in self.pk) or (t[1].upper()=='AKILLI_KART' and n.lower()=='bakiye'):continue
            req=not c['nullable'] and not c['default'];i=len(fields)
            cell=tk.Frame(form,bg=WHITE,padx=8,pady=6);cell.grid(row=i//2,column=i%2,sticky='nsew')
            label(cell,titles.get(n,n)+(' *' if req else ''),10,ACCENT if req else INK,WHITE,True).pack(anchor='w')
            v=tk.StringVar(value=display(old[n]) if edit else '');options=None
            if typ=='bit':options=['0','1'];v.set(('' if old[n] is None else ('1' if old[n] else '0')) if edit else '')
            if n in fks:
                try:
                    ft,fc=fks[n];options=[display(r[0]) for r in self.query('SELECT '+qi(fc)+' FROM '+qtable(ft)+' ORDER BY '+qi(fc))]
                    if c['nullable'] or c['default']:options=['']+options
                except Exception:self.conn.rollback()
            ent=ttk.Combobox(cell,textvariable=v,values=options,state='readonly',style='Record.TCombobox') if options is not None else ttk.Entry(cell,textvariable=v,style='Record.TEntry')
            ent.pack(fill='x',pady=(4,0));widgets.append(ent)
            hint='Listeden seçin' if options is not None else ('YYYY-AA-GG' if typ=='date' else ('SS:DD:SS' if typ=='time' else ('12.50' if typ in ('decimal','numeric','money','smallmoney','float','real') else ('Varsayılan değer kullanılabilir' if c['default'] and not edit else ''))))
            if hint:label(cell,hint,8,MUTED,WHITE).pack(anchor='w',pady=(2,0))
            fields.append((c,v))
        if widgets:w.after(100,widgets[0].focus_set)
        w.bind('<Escape>',lambda e:w.destroy())
        def save():
            values=[]; names=[]
            try:
                if not edit and t[1].upper()=='AKILLI_KART':
                    for c in self.cols:
                        if c['name'].lower()=='bakiye' and not c['default'] and not c['computed'] and not c['identity']:
                            names.append(c['name']);values.append(Decimal('0'))
                for c,v in fields:
                    raw=v.get(); n=c['name']; typ=c['type'];
                    if edit and (raw==display(old[n]) or (typ=='bit' and raw==('' if old[n] is None else ('1' if old[n] else '0')))):continue
                    if not edit and raw=='' and c['default']:continue
                    if raw=='':
                        if not c['nullable'] and typ not in ('varchar','nvarchar','char','nchar','text','ntext'):raise ValueError(n+' boş bırakılamaz.')
                        if not c['nullable'] and typ in ('varchar','nvarchar','char','nchar','text','ntext'):raise ValueError(n+' boş bırakılamaz.')
                        val=None
                    elif typ in ('int','bigint','smallint','tinyint','bit'):val=int(raw)
                    elif typ in ('decimal','numeric','money','smallmoney'):val=Decimal(raw.replace(',','.'))
                    elif typ in ('float','real'):val=float(raw.replace(',','.'))
                    else:val=raw
                    names.append(n); values.append(val)
                if edit:
                    if not names:w.destroy();return
                    sql='UPDATE '+qtable(t)+' SET '+','.join(qi(n)+'=?' for n in names)+' WHERE '+' AND '.join(qi(n)+'=?' for n in self.pk); values += [old[n] for n in self.pk]
                elif names:sql='INSERT INTO '+qtable(t)+' ('+','.join(map(qi,names))+') VALUES ('+','.join('?' for _ in names)+')'
                else:sql='INSERT INTO '+qtable(t)+' DEFAULT VALUES'
                self.conn.cursor().execute(sql,values);self.conn.commit();w.destroy();self.load_rows();messagebox.showinfo('Başarılı','Kayıt kaydedildi.')
            except Exception as e:self.conn.rollback();messagebox.showerror('Kayıt hatası',str(e),parent=w)
        button(footer,'✓  Kaydet',save).pack(side='right'); button(footer,'Vazgeç',w.destroy,False).pack(side='right',padx=8)
    def delete(self):
        if self.current[1].upper() in READONLY:return
        old=self.selected()
        if old is None:return
        if not self.pk:messagebox.showwarning('İşlem engellendi','Birincil anahtar bulunamadı.');return
        if not messagebox.askyesno('Silme onayı','Seçili kayıt kalıcı olarak silinsin mi?'):return
        try:self.conn.cursor().execute('DELETE FROM '+qtable(self.current)+' WHERE '+' AND '.join(qi(n)+'=?' for n in self.pk),[old[n] for n in self.pk]);self.conn.commit();self.load_rows()
        except Exception as e:self.conn.rollback();messagebox.showerror('Silme hatası',str(e))
    def export(self):
        path=filedialog.asksaveasfilename(defaultextension='.csv',filetypes=[('CSV','*.csv')]);
        if not path:return
        try:
            with open(path,'w',newline='',encoding='utf-8-sig') as f:
                writer=csv.writer(f,delimiter=';');writer.writerow([c['name'] for c in self.cols]);writer.writerows(self.rows)
            messagebox.showinfo('Başarılı','Görüntülenen kayıtlar dışa aktarıldı.')
        except Exception as e:messagebox.showerror('Dosya hatası',str(e))
    def reports(self):
        self.current=None;self.clear();self.mark_nav('reports');self.heading('Raporlar','Kullanım ve finans analizi  /  Tüm kayıtlı dönem')
        if not self.conn:label(self.body,'Önce veritabanına bağlanın.',12,MUTED).pack(anchor='w');return
        toolbar=tk.Frame(self.body,bg=BG);toolbar.pack(fill='x',pady=(0,10));label(toolbar,'EN ÇOK KULLANILANLAR',11,ACCENT,BG,True).pack(side='left');button(toolbar,'⟳  Yenile',self.reports,False).pack(side='right')
        canvas=tk.Canvas(self.body,bg=BG,highlightthickness=0,yscrollincrement=22);canvas.pack(fill='both',expand=True);canvas.wheel_scroll=True
        grid=tk.Frame(canvas,bg=BG);win=canvas.create_window((0,0),window=grid,anchor='nw');grid.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')));canvas.bind('<Configure>',lambda e:canvas.itemconfigure(win,width=e.width))
        for i in range(2):grid.columnconfigure(i,weight=1,uniform='reports')
        def rank(title,subtitle,required,make_sql,money=False):
            try:
                tables=[self.lookup(key) for key,cols in required]
                if not all(self.require_columns(t,cols) for t,(_,cols) in zip(tables,required)):return (title,subtitle,[],money,'Gerekli tablo veya alan bulunamadı.')
                rows=self.query(make_sql(*map(qtable,tables)))
                return (title,subtitle,rows,money,None)
            except Exception:self.conn.rollback();return (title,subtitle,[],money,'Veriler okunamadı.')
        def usage_sql(b,h,key,name):
            return f'SELECT TOP (5) h.{qi(name)}, COUNT_BIG(*) AS n FROM {b} b JOIN {h} h ON b.{qi(key)}=h.{qi(key)} GROUP BY h.{qi(key)},h.{qi(name)} ORDER BY n DESC,h.{qi(name)},h.{qi(key)}'
        specs=[
          rank('En Çok Kullanılan Hatlar','Kayıtlı biniş hareketi sayısı',[('BINIS_HAREKETI',['HatID']),('HAT',['HatID','HatAdi'])],lambda b,h:usage_sql(b,h,'HatID','HatAdi')),
          rank('En Çok Kullanılan Duraklar','Kayıtlı biniş hareketi sayısı',[('BINIS_HAREKETI',['DurakID']),('DURAK',['DurakID','DurakAdi'])],lambda b,h:usage_sql(b,h,'DurakID','DurakAdi')),
          rank('En Çok Bakiye Yüklenen Kartlar','Toplam yükleme tutarı (TL)',[('BAKIYE_YUKLEME',['KartNo','YuklenenTutar'])],lambda b:f'SELECT TOP (5) KartNo,SUM(YuklenenTutar) AS n FROM {b} GROUP BY KartNo ORDER BY n DESC,KartNo',True),
          rank('En Çok Tercih Edilen Yükleme Kanalları','Yükleme işlem sayısı',[('BAKIYE_YUKLEME',['KanalID']),('YUKLEME_KANALI',['KanalID','KanalAdi'])],lambda b,h:usage_sql(b,h,'KanalID','KanalAdi'))]
        for i,(title,subtitle,rows,money,error) in enumerate(specs):
            panel=tk.Frame(grid,bg=WHITE,padx=14,pady=12,highlightbackground=BORDER,highlightthickness=1);panel.grid(row=i//2,column=i%2,sticky='nsew',padx=5,pady=5)
            label(panel,title,13,INK,WHITE,True).pack(anchor='w');label(panel,subtitle+'  •  İlk 5',9,MUTED,WHITE).pack(anchor='w',pady=(2,8))
            if error or not rows:label(panel,error or 'Henüz kayıt yok.',10,MUTED,WHITE).pack(anchor='w',pady=10);continue
            peak=max([float(r[1] or 0) for r in rows]+[1]);prev=None;place=0
            for j,(name,val) in enumerate(rows):
                if j==0 or val!=prev:place=j+1
                prev=val;line=tk.Frame(panel,bg=WHITE);line.pack(fill='x',pady=(5,1));label(line,f'{place}.  {name if name is not None else "—"}',10,INK,WHITE).pack(side='left',fill='x',expand=True);amount=(f'{val or 0:,.2f} TL' if money else str(val or 0));label(line,amount,10,ACCENT,WHITE,True).pack(side='right')
                bar=tk.Canvas(panel,height=8,bg=WHITE,highlightthickness=0);bar.pack(fill='x',pady=(0,3))
                def draw(e,bar=bar,ratio=max(0,float(val or 0))/peak,color=ORANGE if place==1 else GOLD):
                    bar.delete('all');bar.create_rectangle(0,0,e.width,8,fill=PEACH,outline='');bar.create_rectangle(0,0,e.width*ratio,8,fill=color,outline='')
                bar.bind('<Configure>',draw)
        label(grid,'Not: Biniş sıralamaları tüm kayıtlı hareketleri içerir; eşit değerler aynı sırayı paylaşır.',9,MUTED,BG).grid(row=2,column=0,columnspan=2,sticky='w',padx=5,pady=10)
    def close(self):
        if self.conn:self.conn.close()
        self.destroy()

if __name__=='__main__': App().mainloop()
