import json
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

def on_message(client, userdata, msg):

    data = json.loads(msg.payload.decode())

    print("Received data:", data)

    if data["type"] == "temperature" and data["value"] > 28:

        command = {
            "command": "activate_cooling",
            "intensity": "high"
        }

        client.publish("commands/serra01/cooling", json.dumps(command))
        print("Cooling command sent")

client = mqtt.Client()
client.on_message = on_message

client.connect(BROKER, PORT)
client.subscribe("greenfield/serra01/#")

print("Consumer running...")

client.loop_forever()
