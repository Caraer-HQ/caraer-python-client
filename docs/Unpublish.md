# Unpublish


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** |  | [optional] 
**target_page_uuid** | **str** |  | [optional] 
**external_url** | **str** |  | [optional] 
**status** | **int** |  | [optional] 
**notice** | [**Notice**](Notice.md) |  | [optional] 

## Example

```python
from caraer_client.models.unpublish import Unpublish

# TODO update the JSON string below
json = "{}"
# create an instance of Unpublish from a JSON string
unpublish_instance = Unpublish.from_json(json)
# print the JSON string representation of the object
print(Unpublish.to_json())

# convert the object into a dict
unpublish_dict = unpublish_instance.to_dict()
# create an instance of Unpublish from a dict
unpublish_from_dict = Unpublish.from_dict(unpublish_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


