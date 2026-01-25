from django import forms
from davlat.models import Davlat
#
# class DavlatForm(forms.Form):
#     nomi=forms.CharField(max_length=200)
#     Poytaxti=forms.CharField(max_length=200)
#     aholisoni=forms.IntegerField()
#     bayrogi=forms.ImageField()
#     maydoni=forms.FloatField()
#     valyutasi=forms.CharField(max_length=30)
#     rasmlari=forms.ImageField()

#
class DavlatForm(forms.ModelForm):
    class Meta:
        model = Davlat
        fields = ['nomi','Poytaxti','aholisoni','bayrogi','maydoni','valyutasi','rasmlari']