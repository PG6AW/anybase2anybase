a2d={"0":0,"1":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"a":10,"b":11,"c":12,"d":13,"e":14,"f":15,"g":16,"h":17,"i":18,"j":19,"k":20,"l":21,"m":22,"n":23,"o":24,"p":25,"q":26,"r":27,"s":28,"t":29,"u":30,"v":31,"w":32,"x":33,"y":34,"z":35}
d2a={}
for i in range(len(a2d)):
    d2a[list(a2d.values())[i]]=list(a2d.keys())[i]
def any2dec(base:int,num:str):
    global a2d
    e_=False
    _e=""
    if "e-" in str(num):
        e_=True
        _e+=str(num)[str(num).index("("):]
        num=str(num)[:str(num).index(".")]
    try: base=int(base)
    except TypeError: return "!!! Enter a valid integer for base !!!"
    if str(num)[0]==".":
        num="0"+str(num)
    if str(num).count(".")>1:
        return "Abnormal format! Use only one fraction point for float numbers!"
    if base==0:
        return "Zero Division Error! Base should not be 0 !!!"
    if base<=1:
        return "Enter a valid base!"
    num=num.lower()
    num_=num
    if "." in str(num_):
        try:
            if int(str(num)[str(num).index(".")+1:])==0:
                num_=str(num_)[:str(num_).index(".")]
        except ValueError:
            pass
    fract=False
    if "." in str(num_):
        for i in str(num_)[str(num_).index(".")+1:]:
            if a2d[i]>=base:
                return "Invalid base for fractional number! Choose a base that is at least one step above the largest fractional-digit or otherwise, a number with its largest fractional-digit being at least one step below the chosen base!"
        for i in str(num_)[::-1]:
            if i=="0" and len(str(num_)[str(num_).index(".")+1:])>1:
                num_=str(num_)[:len(str(num_))-1]
            else:
                break
        fraction_,fraction,backup_=str(num_)[str(num_).index(".")+1:],0.0,""
        for i in fraction_[::-1]:
            if fraction>=1:
                break
            backup_=fraction
            fraction+=a2d[i]
            fraction/=base
        if fraction>=1:
            fraction=backup_
        if "e" in str(fraction):
            c_=0
            while ".0" not in str(fraction)[len(str(fraction))-2:len(str(fraction))]:
                fraction*=10
                c_+=1
            zeroz=c_-len(str(int(fraction)))
            fraction=f'0.{zeroz*"0"}{str(fraction)[:str(fraction).index(".")]}'
        fraction=str(fraction)
        num_=str(num_)[:str(num_).index(".")]
        fract=True
    for i in str(num_):
        try: a2d[i]
        except KeyError: return "《 Digits can include nothing other than numbers from 0 to 9 or characters from A to Z 》"
        if a2d[i]>=base:
            return "Invalid base for number! Choose a base that is at least one step above the largest digit or otherwise, a number with its largest digit being at least one step below the chosen base!"
    pow_,result=0,0
    for i in str(num_).lower()[::-1]:
        result+=int(a2d[i])*base**pow_
        pow_+=1
    if fract:
        result=str(result)+fraction[1:]
#        if len(str(fraction)[2:])>14:
#            result=str(result)[:str(result).index(".")+1]+str(fraction)[2:15]
    if e_:
        return f'{result}.0 + {_e}'
    return str(result)
    
def dec2any(base:int,num:int):
    global d2a
    e_=False
    _e=""
    if "e-" in str(num):
        e_=True
        _e+=str(num)[str(num).index("("):]
        num=int(str(num)[:str(num).index(".")])
    num1=num
    if "." in str(num):
        num1=str(num)[:str(num).index(".")]+str(num)[str(num).index(".")+1:]
    try: errmsg="!!! Enter a valid integer !!!";int(num1);base=int(base)
    except TypeError: return errmsg
    except ValueError: return errmsg
    if str(num)[0]==".":
        num="0"+str(num)
    if str(num).count(".")>1:
        return "Abnormal format! Use only one fraction point for fractional numbers!"
    if base==0:
        return "Zero Division Error! Base should not be 0 !!!"
    if base<=1:
        return "Enter a valid base!"
    result,num_,base_="",str(num),base
    fract=False
    if "." in str(num_):
        fraction="."
        fraction_=float(f'0.{str(num_)[str(num_).index(".")+1:]}')
        frc_c=len(str(num_)[str(num_).index(".")+1:])
        while fraction_!=0 and len(fraction)<40 and frc_c!=0:
            fraction_*=base
            _fraction=int(fraction_)
            if "e" in str(fraction_):
                fraction+=d2a[_fraction]
                fraction_-=_fraction
            else:
                fraction+=d2a[int(str(fraction_)[:str(fraction_).index(".")])]
                fraction_=float("0."+str(fraction_)[str(fraction_).index(".")+1:])
            frc_c-=1
        num_=int(str(num)[:str(num).index(".")])
        if fraction[fraction.index(".")+1:]!="":
            fract=True
    num_,num__=int(num_),int(num_)
    while num_>1:
        if num__>=base:
            remain=str(d2a[num_%base])
            num_//=base
            result+=remain
        else:
            result=d2a[num_]
            base_=0
            break
    if num_<base_:
        result+=str(d2a[num_])
    if result[len(result)-1]=="0" and len(result)>1:
        result=result[:len(result)-1]
    if fract:
        return result[::-1]+fraction
    if e_:
        return f'{result}.0 + {_e}《Fraction-On-Base10》'
    return result[::-1]
    
def any2any(num:str,base1:int,base2:int):
    num,base1,base2=str(num).lower(),int(base1),int(base2)
    while " " in num:
        num=list(num)
        num.remove(" ")
        num="".join(num)
    for i in num:
        if i==".":
            continue
        else:
            try:
                if a2d[i]>=base1:
                    return "Any digit in the provided number, must not equal or exceed its base! Consider upgrading to a higher base or match your digit case against the current base; Only then, you may want to try again!"
            except KeyError:
                return "invalid digit input!"
    if "." not in num:
        output_=str(dec2any(base2,any2dec(base1,num)))
    else:
        if num[0]=="." or num[len(num)-1]==".":
            if num[0]==".":
                num_="0"
            else:
                num_=num[:num.index(".")]
            if num[len(num)-1]==".":
                _num=".0"
            else:
                _num="0."+num[num.index(".")+1:]
            if num_=="0" and _num==".0":
                return "0.0"
            if num_=="0":
                try: output_= str(dec2any(base2,float(any2dec(base1,_num))))
                except ValueError:
                    output_= str(dec2any(base2,float(any2dec(base1,_num))))
            if _num==".0":
                output_=str(dec2any(base2,any2dec(base1,num_)))+".0"
        else:
            num_=num[:num.index(".")]
            _num="0."+num[num.index(".")+1:]
            try: output_=str(dec2any(base2,any2dec(base1,num_)))+str(dec2any(base2,float(any2dec(base1,_num))))[1:]
            except ValueError:
                output_=str(dec2any(base2,any2dec(base1,num_)))+str(dec2any(base2,any2dec(base1,_num)))[1:]
            except TypeError:
                output_=str(dec2any(base2,any2dec(base1,num_)))+str(dec2any(base2,any2dec(base1,_num)))[1:]
    return output_
    
    
import datetime
t=datetime.datetime.now()
print(any2any("zhu5f.zzzzzzz",36,36), datetime.datetime.now()-t)
#print(dec2any(10,"6.00000001"))
#print(any2dec(36,"io.zzzzzzzzzzzzzzzz"))
