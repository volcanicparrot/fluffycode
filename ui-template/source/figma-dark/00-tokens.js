// Pending Figma execution. Run once before the numbered screen scripts.
const c=$fig.varCollection({name:'FluffyCode / Dark',modes:['Dark']});
const colors={background:'#000000',surface:'#101013',text:'#F5F3F8',muted:'#A3A0AC',violet:'#A891E6',violetLight:'#C4B4EE',teal:'#65BCA6',peach:'#F2AF83',line:'#29272F'};
for(const[name,value]of Object.entries(colors))c.colorVar({name:'color/'+name,values:{Dark:value},scopes:['FRAME_FILL','SHAPE_FILL','TEXT_FILL','STROKE_COLOR']});
$fig.get('0:1').set({name:'FluffyCode · Dark learning UI'});
await $fig.done();return{collection:c.id};
