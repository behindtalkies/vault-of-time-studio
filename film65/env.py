from lib import *
def light(s,sky=.55,sun=4.2,el=38,az=215):
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n.get('Background') or n.new('ShaderNodeBackground');t=n.new('ShaderNodeTexSky')
    for ty in('MULTIPLE_SCATTERING','NISHITA'):
        try:t.sky_type=ty;break
        except Exception:pass
    t.sun_elevation=math.radians(el);t.sun_rotation=math.radians(az);t.sun_disc=False;l.new(t.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=sky*.3
    d=bpy.data.lights.new('sun','SUN');d.energy=sun;d.angle=.03;d.color=(1,.90,.76);o=link(bpy.data.objects.new('sun',d));a,e=math.radians(az),math.radians(el);v=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
