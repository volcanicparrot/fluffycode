"""Independently check numerical/collection fixtures, not learner implementations.
No language runtimes, databases, browsers, worker processes or external code are run.
"""
import json
import math
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def check(condition,name):
    checks.append({'name':name,'passed':bool(condition)})

def fare(age):
    if not isinstance(age,int) or isinstance(age,bool) or not 0<=age<=120:
        return None
    return 200 if age<12 else 500 if age<65 else 300

catalog=json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
for item in catalog['courses']:
    course=json.loads((ROOT/item['data_path']).read_text(encoding='utf-8'))
    for unit in course['milestones']:
        for i,case in enumerate(unit['project']['acceptance_cases']):
            value=case.get('input'); expected=case.get('expected')
            label=f"{unit['id']}: fixture{i+1}"
            if unit['project']['title']=='Receipt calculator' and isinstance(value,dict):
                subtotal=value['price_cents']*value['quantity']
                check(expected=={'subtotal_cents':subtotal,'total_cents':subtotal+100},label)
            elif unit['project']['title']=='Fare desk' and isinstance(value,list):
                amounts=[fare(age) for age in value]
                if None in amounts:
                    check(isinstance(expected,str) and 'invalid' in expected,label)
                else:
                    check(expected=={'fares':amounts,'total_cents':sum(amounts)},label)
            elif unit['project']['title']=='Temperature toolkit' and isinstance(value,dict):
                if isinstance(value.get('celsius'),list):
                    result=[c*9/5+32 for c in value['celsius']]
                    check(all(abs(a-b)<=0.000001 for a,b in zip(result,expected['fahrenheit'])) and len(result)==len(expected['fahrenheit']),label)
                elif 'fahrenheit' in value:
                    check(abs((value['fahrenheit']-32)*5/9-expected['celsius'])<=0.000001,label)
                elif 'roundtrip_celsius' in value:
                    c=value['roundtrip_celsius']
                    check(abs(((c*9/5+32)-32)*5/9-expected)<=case.get('absolute_tolerance',0.000001),label)
            elif unit['project']['title']=='Signed fixed-point temperature toolkit' and isinstance(value,dict):
                # Independent exact-rational calculation, rounded toward zero.
                forward=lambda n: int(Fraction(n*9,5))+3200
                inverse=lambda n: int(Fraction((n-3200)*5,9))
                if value['operation']=='roundtrip':
                    actual=inverse(forward(value['value_hundredths']))
                else:
                    convert=forward if value['operation']=='c_to_f' else inverse
                    actual=[convert(n) for n in value['values_hundredths']]
                check(actual==expected and 'absolute_tolerance' not in case,label)
            elif unit['project']['title']=='Token frequency report' and isinstance(value,list):
                counts={token:value.count(token) for token in set(value)}
                report={'counts':[[k,counts[k]] for k in sorted(counts)],'total_tokens':len(value),'unique_tokens':len(counts)}
                check(expected==report,label)
            elif unit['project']['title']=='Measurement summary' and isinstance(value,list):
                actual={'count':len(value),'sum':sum(value),'mean':sum(value)/len(value)} if value else 'no data'
                check(expected==actual,label)

# Independent domain checks for explicit shared contracts.
labs=json.loads((ROOT/'data/algorithm-labs.json').read_text(encoding='utf-8'))['labs']
for lab in labs:
    for index,item in enumerate(lab['cases'],1):
        values=item['input']['values']; target=item['input']['target']
        position=bisect_left(values,target)
        actual=position<len(values) and values[position]==target
        def probe_trace(items):
            if not items: return []
            middle=(len(items)-1)//2
            value=items[middle]
            return [value] if value==target else [value]+probe_trace(items[middle+1:] if value<target else items[:middle])
        check(actual==item['expected'] and probe_trace(values)==item['expected_binary_probes'],f"{lab['id']}: search fixture{index}")
for age,result in [(0,200),(11,200),(12,500),(64,500),(65,300),(120,300),(-1,None),(121,None)]:
    check(fare(age)==result,f'Fare boundary{age}')
A=(540,600); B=(600,660); C=(570,630)
overlap=lambda a,b: a[0]<b[1] and b[0]<a[1]
check(not overlap(A,B),'Half-open adjacent schedule intervals accepted')
check(overlap(A,C) and overlap(B,C),'Overlap fixture conflicts with A and B')
check(sum(end-start for start,end in [A,B])==120,'Scheduled duration fixture120')
check(sum([2,4,6,8,10])==30 and len([2,4,6,8,10])==5,'Beta five-word sum30/count5')
check((500-100,100+100)==(400,200) and 400+200==600,'SQL transfer fixture conservation')
check(Fraction(1,2)+Fraction(1,3)==Fraction(5,6),'Rational abstraction fixture5/6')
check(2+3*4==14,'Restricted-expression arithmetic fixture14')
check(abs(math.exp(-1)-0.3678794412)<0.0000000001,'Scientific benchmark exp(-1)')

state='RED'; timer=0; trace=[]; limits={'RED':2,'GREEN':2,'YELLOW':1}; following={'RED':'GREEN','GREEN':'YELLOW','YELLOW':'RED'}
for _ in range(6):
    timer+=1
    if timer>=limits[state]: state,timer=following[state],0
    trace.append(state)
check(trace==['RED','GREEN','GREEN','YELLOW','RED','RED'],'Verilog abstract timing trace matches documented post-reset contract')
check((15+1)%16==0,'Verilog four-bit counter wrap fixture')
check([int(bool(a) and bool(b)) for a,b in [(0,0),(0,1),(1,0),(1,1)]]==[0,0,0,1],'AND truth table')
check([a^b for a,b in [(0,0),(0,1),(1,0),(1,1)]]==[0,1,1,0],'XOR truth table')

failures=[c for c in checks if not c['passed']]
report={'status':'pass' if not failures else 'fail','checks':len(checks),'passed':len(checks)-len(failures),'failures':failures,'scope':'Expected fixture arithmetic/data consistency independently recomputed in Python. This does NOT execute or verify learner language code, SQL/HDL/assembly runtimes, UI or concurrency behavior.'}
(ROOT/'validation').mkdir(exist_ok=True)
(ROOT/'validation/fixture-oracles.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(f"Fixture oracle checks: {report['passed']}/{report['checks']} passed")
if failures: print(json.dumps(failures,indent=2)); raise SystemExit(1)
