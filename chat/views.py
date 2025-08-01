from django.shortcuts import render, redirect
from chat.models import Room, Message
from django.http import HttpResponse, JsonResponse

# Create your views here.
def home(request):
    return render(request, 'home.html')

def room(request, room):
    username = request.GET.get('username')
    room_details = Room.objects.get(name=room)
    return render(request, 'room.html', {
        'username': username,
        'room': room,
        'room_details': room_details
    })

def checkview(request):
    room = request.POST['room_name']
    username = request.POST['username']

    if Room.objects.filter(name=room).exists():
        return redirect('/'+room+'/?username='+username)
    else:
        new_room = Room.objects.create(name=room)
        new_room.save()
        return redirect('/'+room+'/?username='+username)

def send(request):
    message = request.POST['message']
    username = request.POST['username']
    room_id = request.POST['room_id']

    new_message = Message.objects.create(value=message, user=username, room=room_id)
    new_message.save()
    return HttpResponse('Message sent successfully')

def getMessages(request, room):
    room_details = Room.objects.get(name=room)

    messages = Message.objects.filter(room=room_details.id)
    return JsonResponse({"messages":list(messages.values())})









# from django.shortcuts import render, redirect
# from chat.models import Room, Message
# from django.http import HttpResponse

# # Home Page
# def home(request):
#     return render(request, 'home.html')

# # Room View
# def room_view(request, room):  # ✅ renamed function from Room to room to avoid conflict with the model
#     username = request.GET.get('username')
#     try:
#         room_details = Room.objects.get(name=room)
#     except Room.DoesNotExist:
#         return HttpResponse("Room does not exist", status=404)

#     return render(request, 'room.html', {
#         'username': username,
#         'room': room,
#         'room_details': room_details
#     })

# # Room creation or redirect
# def checkview(request):
#     room = request.POST['room_name']
#     username = request.POST['username']

#     if Room.objects.filter(name=room).exists():
#         return redirect('/' +room+ '/?username=' +username)  # ✅ fixed hardcoded string
#     else:
#         new_room = Room.objects.create(name=room)
#         new_room.save()
#         return redirect('/' +room+ '/?username=' +username)

# # Send message
# # def send(request):
# #     message = request.POST['message']
# #     username = request.POST['username']
# #     room_id = request.POST['room_id']

# #     new_message = Message.objects.create(value=message, name=username, room_id=room_id)
# #     new_message.save()
# #     return HttpResponse('Message sent successfully')

# def send(request):
#     message = request.POST['message']
#     username = request.POST['username']
#     room_id = request.POST['room_id']

#     try:
#         room = Room.objects.get(id=room_id)
#         new_message = Message.objects.create(value=message, name=username, room=room)
#         new_message.save()
#         return HttpResponse('Message sent successfully')
#     except Room.DoesNotExist:
#         return HttpResponse('Invalid room', status=400)


