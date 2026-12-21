# CssLength

A number means pixels. A CSS string accepts px, %, em, rem, vh, vw or no suffix (unitless). Examples include 16, 50%, 1.25rem and the string 1.5. An object with value and optional unit defaults to px. Pixel values read back as numbers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **float** |  | 
**unit** | **str** |  | [optional] [default to 'px']

## Example

```python
from caraer_client.models.css_length import CssLength

# TODO update the JSON string below
json = "{}"
# create an instance of CssLength from a JSON string
css_length_instance = CssLength.from_json(json)
# print the JSON string representation of the object
print(CssLength.to_json())

# convert the object into a dict
css_length_dict = css_length_instance.to_dict()
# create an instance of CssLength from a dict
css_length_from_dict = CssLength.from_dict(css_length_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


