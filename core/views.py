from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render, get_object_or_404, redirect
from core.forms import HotelForm

from core.models import Hotel, RoomType, Room


def index_view(request):
    return HttpResponse("<h1>Page was found</h1> "
                        "<h6> Test </h6>")

def list_hotels_view(request):
    print(request.user)
    hotels = Hotel.objects.filter(user=request.user)
    context = {'hotels': hotels}
    return render(request, 'core/list_hotels.html', context)

def list_room_types(request, hotel_id):
    print(request.user)
    hotel = get_object_or_404(Hotel, id=hotel_id)
    room_types = RoomType.objects.filter(hotel=hotel)
    context = {
        "hotel": hotel,
        "room_types": room_types,
    }
    return render(request, 'core/list_room_types.html', context)

def list_rooms_by_room_type(request, hotel_id, room_type_id):
    hotel = get_object_or_404(Hotel, id=hotel_id)
    room_type = get_object_or_404(RoomType, id=room_type_id, hotel=hotel)
    print(room_type)
    rooms = Room.objects.filter(room_type=room_type)
    print(rooms)
    context = {
        'hotel': hotel,
        'room_type': room_type,
        'rooms': rooms,
    }
    return render(request, 'core/list_rooms.html', context)

def test_ui(request):
    return render(request, 'core/test_ui.html')

def delete_hotel(request, hotel_id):
    hotel = Hotel.objects.get(pk=hotel_id)
    print(f'hotel deleted: {hotel} ')
    hotel.delete()
    return redirect('list_hotels_view')

def add_hotel(request):
    form_errors = None
    if request.method == 'POST':
        print("POST REQUEST")
        form = HotelForm(request.POST)

        if form.is_valid():
            print("form is valid")
            form.save()
            print("form is saved")
            return redirect('list_hotels_view')
        else:
            print(f"Error in form, {form.errors}")
            # form = HotelForm()
            context = {'form': form, 'form_errors': form.errors}
            # return render(request, 'core/add_hotel.html', context)
    else:
        print("GET REQUEST called")
        form = HotelForm()
        context = {'form': form, 'form_errors': form.errors}
    return render(request, 'core/add_hotel.html', context)

def edit_hotel(request, hotel_id):
    # hotel = Hotel.objects.get(pk=hotel_id)
    hotel = get_object_or_404(Hotel, pk=hotel_id)
    print(f'Hotel: {hotel} ')
    form_errors = None
    if request.method == 'POST':
        print(f'Hotel: {hotel}')
        form = HotelForm(request.POST, instance=hotel)
        print(f'form {form}')
        if form.is_valid():
            print("form is valid")
            form.save()
            return redirect('list_hotels_view')
        else:
            print(f"Error in form, {form.errors}")
        # If invalid, fall through to render the same form with errors
    else:
        form = HotelForm(instance=hotel)
    context = {'form': form}
    return render(request, 'core/edit_hotel.html', context)

    # if request.method == 'POST':
    #     form = HotelForm(request.POST, instance=hotel)
    #     if form.is_valid():
    #         form.save()
    #         return redirect('list_hotels_view')
    #     else:
    #         pass
    #
    # else:
    #     form = HotelForm(instance=hotel)
    #     context = {'form': form, 'form_errors': form.errors}
    #     return render(request, 'core/add_hotel.html', context)