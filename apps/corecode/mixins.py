from django.contrib import messages


class DeleteMessageMixin:
    """Show a success toast after a DeleteView deletes its object.

    Since Django 4, DeleteView handles POST through form_valid() and no longer
    calls delete(), so messages added in a delete() override never appear.
    """

    success_message = "ລົບຂໍ້ມູນສຳເລັດ"

    def form_valid(self, form):
        response = super().form_valid(form)
        if self.success_message:
            messages.success(self.request, self.success_message)
        return response
