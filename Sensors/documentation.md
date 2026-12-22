warning : using pressure sensors means using a raspberry pi

how does that work ?
https://www.raspberrypi-france.fr/guide/quest-ce-quun-raspberry-pi/ --> wifi and BLE

https://components101.com/sensors/piezoelectric-sensor --> pressure sensor
https://en.wikipedia.org/wiki/Velostat --> what we will use, it is used in shoes that light up
https://www.mdpi.com/2571-5577/6/5/84 --> example of use of velostat
https://www.youtube.com/watch?v=8SQOBF0_80Y --> tuto de comment l'utiliser

# problem : velostat impossible to find
https://www.amazon.com/SF15-600-Pressure-Resistor-Electronics-Wearable/dp/B08SJ3722C/ref=sr_1_1?dib=eyJ2IjoiMSJ9.ih1BiWlpRy0jiZYgUe5j0-KdyH9BG3fHhkDrG5UHITmwNrrokXdCLZuJIMxJhm3o1RtGuB-FHk29yA5wa_9egA.z17cgeNi1P8koF_9Y447vrGQVbrSroYJFuQ_z7vLuno&dib_tag=se&keywords=velostat&qid=1797325217&sr=8-1 --> possible solution ? too sensitive (yes 10kg)?
https://www.lazada.sg/products/-i14001178965-s125052231704.html --> possible solution : measure pressure in four different points on the chair (mais le site est pas fiable)
https://www.amazon.fr/DIYmalls-Capteur-Demi-Pont-contrainte-amplificateur/dp/B07FMN1DBN --> final solution ? pressure in four different points (allows to measure up to 200kg), a module to transfer it to the raspberry pi.


# first data processing
https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker --> keep only landmarks
https://docs.ultralytics.com/tasks/pose --> same but different landmarks
https://mmpose.com/what-is-mmpose/ --> another
https://deeplabcut.github.io/DeepLabCut/README.html --> for animals

Problem : we want to analyse the posture, and in all the simplest models, the data we collect doesn't allow us to do that (there is not many landmarks in the neck/shoulders/back) but maybe it can be enough
Idea : we use the landmarks of ears, neck, shoulders to check if the back and the neck are straight, combining front and side view (model retained : https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
For the feet : we use data on the heel and toes placements

Remaining issue : i'm not sure how to deduce the neck and back posture from the ears and shoulders placement

https://huggingface.co/spaces/dfki-av/spinepose-demo -> a lot of points, including for the spine
