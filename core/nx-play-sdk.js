export class NXPlay extends EventTarget {
 constructor(){super();this.game="lobby";this.devices=new Map();}
 emit(type,detail){this.dispatchEvent(new CustomEvent(type,{detail}));}
 connect(id,send){this.devices.set(id,send);send({type:"game",game:this.game});this.emit("connect",id);}
 disconnect(id){this.devices.delete(id);this.emit("disconnect",id);}
 select(game){this.game=game;for(const send of this.devices.values())send({type:"game",game});this.emit("game",game);}
 input(id,data){if(this.devices.has(id))this.emit("input",{id,data});}
}
window.nxSDK=new NXPlay();