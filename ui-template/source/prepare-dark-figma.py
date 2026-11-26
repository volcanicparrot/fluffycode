"""Prepare editable $fig scripts from the measured local revision.

Does not contact Figma. Scripts are pending execution when its tool limit clears.
"""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "source" / "figma-dark"


BUILDER = r'''
const palette={background:'#000000',surface:'#101013',text:'#F5F3F8',muted:'#A3A0AC',violet:'#A891E6',violetLight:'#C4B4EE',teal:'#65BCA6',peach:'#F2AF83',line:'#29272F'};
const collection=$fig.getVarCollection('FluffyCode / Dark');
const tokens=Object.fromEntries(Object.keys(palette).map(k=>[k,collection.getVar('color/'+k)]));
function paint(color){const c=figma.util.rgb(color);const key=Object.keys(palette).find(k=>{const p=figma.util.rgb(palette[k]);return Math.abs(p.r-c.r)<.002&&Math.abs(p.g-c.g)<.002&&Math.abs(p.b-c.b)<.002;});return key?{type:'SOLID',color:tokens[key]}:figma.util.solidPaint(color);}
function gradient(source){const matches=[...source.matchAll(/rgba?\([^)]+\)(?:\s+([\d.]+)%)?/g)];if(matches.length<2)return null;const deg=Number(source.match(/([\d.]+)deg/)?.[1]||180)*Math.PI/180;return{type:'GRADIENT_LINEAR',gradientTransform:[[Math.cos(deg),Math.sin(deg),0],[-Math.sin(deg),Math.cos(deg),.5]],gradientStops:matches.map((m,i)=>({position:m[1]?Number(m[1])/100:i/(matches.length-1),color:figma.util.rgba(m[0].replace(/\s+[\d.]+%$/,''))}))};}
function shadows(source){if(!source||source==='none')return[];return source.split(/,(?![^()]*\))/).map(part=>{const color=part.match(/rgba?\([^)]+\)/)?.[0];const nums=part.replace(/rgba?\([^)]+\)/,'').match(/-?[\d.]+px/g)?.map(parseFloat)||[];if(!color||nums.length<2)return null;return{type:part.includes('inset')?'INNER_SHADOW':'DROP_SHADOW',visible:true,color:figma.util.rgba(color),offset:{x:nums[0],y:nums[1]},radius:Math.max(0,nums[2]||0),spread:nums[3]||0,blendMode:'NORMAL'};}).filter(Boolean);}
const components=new Map();const icons=new Map();const links=[];const defined=[];
function make(d,root=false,textProps=null){
 const pos={x:root?0:d.x,y:root?0:d.y};
 if(d.kind==='text'){const style=d.weight>=750?'ExtraBold':d.weight>=650?'Bold':d.weight>=550?'SemiBold':d.weight>=450?'Medium':'Regular';const n=$fig.text({name:d.name,characters:d.text,...pos,width:Math.max(1,d.width),fontName:{family:d.font,style:d.font==='Roboto Mono'?(d.weight>=550?'Medium':'Regular'):style},fontSize:d.size,lineHeight:{unit:'PIXELS',value:d.lineHeight},letterSpacing:{unit:'PIXELS',value:d.spacing},fills:[paint(d.color)],textAutoResize:'HEIGHT'});if(textProps){const key='Text '+textProps.length;n.textProp(key);textProps.push(d.text);}return n;}
 if(d.kind==='svg'){if(!icons.has(d.svg)){const main=$fig.svgComponent(d.svg,{name:'R4 / Icon / '+icons.size,x:4400+(icons.size%8)*70,y:componentOffset+Math.floor(icons.size/8)*70});icons.set(d.svg,main);}return $fig.instance(icons.get(d.svg),{name:d.name,...pos,width:d.width,height:d.height});}
 if(d.kind==='mascot')return $fig.instance('3:15',{name:'Nubi / approved mascot',...pos,width:d.width,height:d.height});
 if(d.component&&!root){const key=d.component+'/'+Math.round(d.width);if(!components.has(key)){const props=[];const main=make({...d,component:null},true,props);main.set({name:'R4 / '+key,x:3500,y:componentOffset+defined.length*150});components.set(key,{main,props});defined.push(main);}const info=components.get(key);const texts=[];const collect=n=>{if(n.kind==='text')texts.push(n.text);for(const c of n.children||[])collect(c);};collect(d);const inst=$fig.instance(info.main,{name:d.component,...pos,props:Object.fromEntries(info.props.map((_,i)=>['Text '+i,texts[i]||'']))});if(d.view)links.push([inst,d.view]);return inst;}
 const children=(d.children||[]).map(c=>make(c,false,textProps));const fill=d.gradient?gradient(d.gradient):null;const opts={name:d.name,...pos,width:d.width,height:d.height,fills:fill?[fill]:d.background?[paint(d.background)]:[],cornerRadius:d.radius||0,clipsContent:!!d.clip,effects:shadows(d.shadow),opacity:d.opacity??1};if(d.border?.width&&d.border.color!=='rgba(0, 0, 0, 0)'){opts.strokes=[paint(d.border.color)];opts.strokeWeight=d.border.width;}
 const result=root&&textProps?$fig.component(opts,children):$fig.frame(opts,children);if(d.view)links.push([result,d.view]);return result;
}
'''


def compact(node):
    node.pop("id", None)
    if node.get("name") == "sr-only":
        node["children"] = []
    for key in ("x", "y", "width", "height", "size", "lineHeight", "spacing"):
        if key in node:
            node[key] = round(node[key], 2)
    for child in node.get("children", []):
        compact(child)
    return node


def main():
    OUT.mkdir(exist_ok=True)
    bootstrap = """// Pending Figma execution. Run once before the numbered screen scripts.
const c=$fig.varCollection({name:'FluffyCode / Dark',modes:['Dark']});
const colors={background:'#000000',surface:'#101013',text:'#F5F3F8',muted:'#A3A0AC',violet:'#A891E6',violetLight:'#C4B4EE',teal:'#65BCA6',peach:'#F2AF83',line:'#29272F'};
for(const[name,value]of Object.entries(colors))c.colorVar({name:'color/'+name,values:{Dark:value},scopes:['FRAME_FILL','SHAPE_FILL','TEXT_FILL','STROKE_COLOR']});
$fig.get('0:1').set({name:'FluffyCode · Dark learning UI'});
await $fig.done();return{collection:c.id};
"""
    (OUT / "00-tokens.js").write_text(bootstrap, encoding="utf-8")
    layouts = json.loads((ROOT / "dark" / "layout.json").read_text(encoding="utf-8"))
    mapping = {"desktop": ("4:132", 0, 100), "learn": ("4:354", 0, 1300), "lesson": ("4:436", 440, 1300), "complete": ("4:492", 880, 1300)}
    for index, layout in enumerate(layouts, 1):
        screen_id, x, y = mapping[layout["id"]]
        data = json.dumps(compact(layout["root"]), separators=(",", ":"), ensure_ascii=False)
        code = f"const componentOffset={(index - 1) * 1800};\n" + BUILDER + f"\nconst data={data};\n"
        code += f"const screen=await figma.getNodeByIdAsync('{screen_id}');for(const n of screen.children)$fig.get(n.id).remove();\n"
        code += f"const children=data.children.map(c=>make(c));$fig.get('{screen_id}').set({{name:{json.dumps(layout['name'])},x:{x},y:{y},width:{layout['width']},height:{layout['height']},fills:[paint('#000000')],cornerRadius:0,effects:[],strokes:[]}}).append(...children);\n"
        code += "await $fig.done();\n"
        code += "const targets={lesson:'4:436',learn:'4:354',complete:'4:492'};for(const[n,target]of links){if(targets[target])await n.node.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:targets[target],navigation:'NAVIGATE',transition:{type:'DISSOLVE',easing:{type:'EASE_OUT'},duration:.2},preserveScrollPosition:false}]}]);}\n"
        code += "const a=screen.query('*').toArray();const counts={};for(const n of a)counts[n.type]=(counts[n.type]||0)+1;return{screen:{id:screen.id,name:screen.name,width:screen.width,height:screen.height},descendants:a.length,types:counts,componentCount:defined.length};\n"
        destination = OUT / f"{index:02}-{layout['id']}.js"
        destination.write_text(code, encoding="utf-8")
        print(f"{destination.name}: {len(code.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
