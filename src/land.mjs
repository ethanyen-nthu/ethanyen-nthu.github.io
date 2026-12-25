import fs from 'fs';import {feature} from 'topojson-client';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json'));
const g=feature(w,w.objects.land);
const r=a=>typeof a[0]==='number'?a.map(n=>Math.round(n*10)/10):a.map(r);
g.features.forEach(f=>{f.properties={};f.geometry.coordinates=r(f.geometry.coordinates)});
fs.writeFileSync('land.json',JSON.stringify(g));
