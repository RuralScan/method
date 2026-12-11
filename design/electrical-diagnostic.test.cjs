const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const data=require('./diagnostics/artibonite-electrical.json');
test('electrical records retain separate sites, components and held identities',()=>{
 const groups=[['site',7,5],['component_or_generator_record',10,4],['held_identity_record',1,1]];
 for(const [group,total,positive] of groups){const rows=data.records.filter(r=>r.reporting_group===group);assert.equal(rows.length,total);assert.equal(rows.filter(r=>r.positive_depth_overlap).length,positive);}
 assert.equal(data.records.filter(r=>r.has_blank_overlap&&!r.positive_depth_overlap).length,8);
 assert.equal(data.records.filter(r=>r.has_blank_overlap&&r.positive_depth_overlap).length,1);
});
test('nested identities and equipment uncertainties survive presentation export',()=>{
 const row=id=>data.records.find(r=>r.id===id);
 assert.equal(row('node/1227254934').parents,'way/106695820');
 assert.equal(row('node/2285222991').parents,'way/49003235');
 assert.equal(row('node/2542389996').reporting_group,'held_identity_record');
 assert.ok(row('node/10560291417').flags.includes('equipment_location: underground'));
 assert.ok(row('node/4534476636').flags.includes('pole_mounted_not_ground_equipment'));
 assert.ok(row('way/148503553').has_blank_overlap);
 assert.equal(data.routes.mapped_km,data.routes.positive_km+data.routes.unresolved_km);
});
test('all records and flags render outside illustrative map container',()=>{
 const html=fs.readFileSync(__dirname+'/visual-method/03-opportunity.html','utf8');
 const block=html.split('<!-- ARTIBONITE-DIAGNOSTIC:START -->')[1].split('<!-- ARTIBONITE-DIAGNOSTIC:END -->')[0];
 for(const r of data.records)assert.ok(block.includes('id="electrical-'+r.id.replace('/','-')+'"'));
 assert.match(block,/changing the illustrative map controls, source, return period or class filters does not recalculate/i);
 assert.match(block,/These diagnostics do not lift the optional hotspot-priority hold/);
 assert.match(block,/excluded from electricity totals/);
});
