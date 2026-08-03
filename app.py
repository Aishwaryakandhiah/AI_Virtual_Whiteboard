import cv2

from config import *

from modules.hand_tracker import HandTracker
from modules.utils import FPSCounter
from modules.drawing import DrawingCanvas
from modules.gesture_detector import GestureDetector
from modules.toolbar import Toolbar
from modules.shapes import ShapeDetector



def main():


    cap = cv2.VideoCapture(0)


    cap.set(
        cv2.CAP_PROP_FRAME_WIDTH,
        CAMERA_WIDTH
    )

    cap.set(
        cv2.CAP_PROP_FRAME_HEIGHT,
        CAMERA_HEIGHT
    )



    tracker = HandTracker(
        max_hands=MAX_HANDS,
        detection_confidence=MIN_DETECTION_CONFIDENCE,
        tracking_confidence=MIN_TRACKING_CONFIDENCE
    )



    fps = FPSCounter()



    canvas = DrawingCanvas(
        CAMERA_WIDTH,
        CAMERA_HEIGHT
    )



    gesture = GestureDetector()

    toolbar = Toolbar()

    shape_detector = ShapeDetector()



    while True:


        success, frame = cap.read()


        if not success:
            break



        frame = cv2.flip(
            frame,
            1
        )



        # Toolbar

        frame = toolbar.draw_toolbar(frame)



        # Hand detection

        frame = tracker.detect_hands(frame)



        landmarks, hand_type = tracker.get_landmarks(frame)



        if landmarks:



            for idx,x,y in landmarks:


                cv2.circle(
                    frame,
                    (x,y),
                    5,
                    PURPLE,
                    cv2.FILLED
                )



            fingers = gesture.fingers_up(
                landmarks,
                hand_type
            )



            cv2.putText(
                frame,
                f"Fingers: {fingers}",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                WHITE,
                2
            )



            # =========================
            # DRAW MODE
            # =========================

            if gesture.is_draw_mode(fingers):


                _,x,y = landmarks[8]


                canvas.draw(
                    x,
                    y
                )



                cv2.putText(
                    frame,
                    "DRAW MODE",
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    GREEN,
                    2
                )





            # =========================
            # SELECTION MODE
            # =========================

            elif gesture.is_selection_mode(fingers):



                # Finish current stroke

                if canvas.is_drawing:


                    stroke = canvas.get_current_stroke()



                    if len(stroke) > 10:


                        detected_shape = shape_detector.detect(
                            stroke
                        )



                        print(
                            "Points:",
                            len(stroke),
                            "Shape:",
                            detected_shape
                        )



                        if detected_shape:



                            shape_data = shape_detector.get_shape_data(
                                stroke,
                                detected_shape
                            )


                            print(
                                "Data:",
                                shape_data
                            )



                            # Remove rough drawing
                            canvas.remove_last_stroke()

                            # Draw perfect shape
                            canvas.draw_shape(
                                detected_shape,
                                shape_data
                            )

                            canvas.end_stroke()

                        else:
                            canvas.end_stroke()

                    else:
                        canvas.end_stroke()

                    canvas.clear_current_stroke()




                _,x,y = landmarks[8]



                if y < TOOLBAR_HEIGHT:



                    color,tool = toolbar.select_tool(
                        x,
                        canvas
                    )



                    if tool == "Brush":


                        canvas.set_brush(
                            color,
                            BRUSH_SIZE
                        )



                    elif tool == "Eraser":


                        canvas.set_brush(
                            ERASER_COLOR,
                            ERASER_SIZE
                        )



                cv2.putText(
                    frame,
                    "SELECTION MODE",
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,255),
                    2
                )





            # =========================
            # NO GESTURE
            # =========================

            else:


                canvas.reset()



        # Merge canvas

        frame = canvas.merge(frame)



        # FPS

        frame = fps.draw(frame)



        cv2.putText(
            frame,
            f"Tool: {toolbar.current_tool}",
            (900,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            WHITE,
            2
        )



        cv2.putText(
            frame,
            f"Undo:{len(canvas.undo_stack)} Redo:{len(canvas.redo_stack)}",
            (850,80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            WHITE,
            2
        )



        cv2.putText(
            frame,
            "S Save | Z Undo | Y Redo | C Clear | Q Quit",
            (20,CAMERA_HEIGHT-20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            WHITE,
            2
        )



        cv2.imshow(
            "AI Virtual Whiteboard",
            frame
        )



        key = cv2.waitKey(1) & 0xFF



        if key == ord("c"):

            canvas.clear()



        elif key == ord("z"):

            canvas.undo()



        elif key == ord("y"):

            canvas.redo()



        elif key == ord("s"):


            filename = canvas.save()


            print(
                "Saved:",
                filename
            )



        elif key == ord("q"):

            break





    cap.release()

    cv2.destroyAllWindows()





if __name__ == "__main__":

    main()