from django.urls import include, path
from core.views import *

urlpatterns = [
    path("index/", index_view, name="index_view"),

    # Hotel URLs
    path("list-hotels/", list_hotels_view, name="list_hotels_view"),
    path('add-hotel', add_hotel, name='add_hotel'),
    path('edit-hotel/<int:hotel_id>', edit_hotel, name='edit_hotel'),
    path('delete-hotel/<int:hotel_id>', delete_hotel, name='delete_hotel'),


    # Room Types URL's
    # path("list-room-types/", list_room_types, name="list_room_types"),
    path("hotel/<int:hotel_id>/room-types/", list_room_types, name="list_room_types"),
    path('hotel/<int:hotel_id>/room-types/<int:room_type_id>/rooms/', list_rooms_by_room_type, name='list_rooms_by_room_type'),
    path('test-ui', test_ui, name='test_ui'),
]
