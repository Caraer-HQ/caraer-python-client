# RecordPreviewSample


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cms_presentation** | [**CmsPreviewPresentationDTO**](CmsPreviewPresentationDTO.md) |  | [optional] 
**cms_react_preview** | [**CmsReactPreviewDTO**](CmsReactPreviewDTO.md) |  | [optional] 

## Example

```python
from caraer_client.models.record_preview_sample import RecordPreviewSample

# TODO update the JSON string below
json = "{}"
# create an instance of RecordPreviewSample from a JSON string
record_preview_sample_instance = RecordPreviewSample.from_json(json)
# print the JSON string representation of the object
print(RecordPreviewSample.to_json())

# convert the object into a dict
record_preview_sample_dict = record_preview_sample_instance.to_dict()
# create an instance of RecordPreviewSample from a dict
record_preview_sample_from_dict = RecordPreviewSample.from_dict(record_preview_sample_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


