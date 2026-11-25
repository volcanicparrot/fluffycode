"""Deterministic fresh cases within the published domains; no inferred requirements."""
import random

from .oracles import reference


def generated_cases(task_id):
    rng = random.Random("fluffycode-1.0:" + task_id)
    inputs = []
    if task_id == "receipt":
        inputs = [{"price_cents":rng.randrange(10001),"quantity":rng.randrange(101)} for _ in range(4)]
    elif task_id == "duration":
        inputs = [{"seconds":n} for n in (60,3599,86399,86400)]
    elif task_id == "fare":
        inputs = [list(range(121)), ["12"], [None], [65,False,12]]
    elif task_id == "running-total":
        inputs = [[rng.randrange(-100,101) for _ in range(size)] for size in (1,3,10,50)]
    elif task_id == "temperature":
        inputs = [{"direction":direction,"values":[-273.15,-12.5,1.25,999]} for direction in ("c_to_f","f_to_c")]
    elif task_id == "clamp":
        inputs = [{"minimum":-5,"maximum":8,"values":[rng.randrange(-15,20) for _ in range(20)]} for _ in range(3)]
    elif task_id in ("tokens","stable-unique"):
        inputs = [[rng.choice(["a","aa","b","code","z"]) for _ in range(size)] for size in (1,12,100)]
    elif task_id == "inventory":
        inputs = [{"initial":rng.randrange(20),"changes":[rng.randrange(-10,11) for _ in range(20)]} for _ in range(3)]
    elif task_id == "parse-integers":
        inputs = [["-","+0","0.0","\t7","7\n","0002","-0003"],["1000000","-1000001","１２","2e3"]]
    elif task_id == "intervals":
        inputs = [[[[0,1],[1,2]],[[0,1],[0,1]],[[3,9],[1,3]],[[2,8],[3,7]]]]
    elif task_id == "search":
        inputs = [{"documents":[{"id":name,"tokens":[rng.choice(["code","learn","x"]) for _ in range(12)]} for name in ("z","a","b","c")],"query":query} for query in ("code","learn","missing")]
    return [{"id":f"{task_id}-generated-{i:02d}","input":value,"expected":reference(task_id,value),"tags":["generated","required"],"comparator":{"kind":"json_exact","absolute_tolerance":0.000001 if task_id=="temperature" else None}} for i,value in enumerate(inputs,1)]
