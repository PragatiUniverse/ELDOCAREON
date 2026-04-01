import json
from channels.generic.websocket import AsyncWebsocketConsumer

class CareonConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]
        if self.user.is_authenticated:
            # Join groups based on roles
            if self.user.role == 'caretaker' or self.user.is_superuser:
                await self.channel_layer.group_add("caretakers", self.channel_name)
            
            # User specific group
            await self.channel_layer.group_add(f"user_{self.user.id}", self.channel_name)
            
            await self.accept()
        else:
            await self.close()

    async def disconnect(self, close_code):
        if self.user.is_authenticated:
            if self.user.role == 'caretaker' or self.user.is_superuser:
                await self.channel_layer.group_discard("caretakers", self.channel_name)
            await self.channel_layer.group_discard(f"user_{self.user.id}", self.channel_name)

    async def receive(self, text_data):
        # Handle incoming messages if needed
        pass

    async def emergency_alert(self, event):
        # Send SOS alert to caretakers
        await self.send(text_data=json.dumps({
            'type': 'emergency',
            'message': event['message'],
            'user': event['user'],
            'timestamp': event['timestamp']
        }))

    async def notification(self, event):
        # Send general notification
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'message': event['message']
        }))
