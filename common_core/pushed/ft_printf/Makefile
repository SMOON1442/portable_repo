CC = cc
CFLAGS = -Wall -Wextra -Werror -I.
SRCS = ft_printf.c \
	   ft_printf_utils.c \
	   srcs/ft_putchar.c \
	   srcs/ft_putstr.c \
	   srcs/ft_putnbr.c \
	   srcs/ft_putunbr.c \
	   srcs/ft_puthex.c \
	   srcs/ft_putupperhex.c \
	   srcs/ft_putaddr.c 

BONUS_SRC = bonus.c \
			bonus_utils.c
BONUS_OBJ = bonus.o \
			bonus_utils.o
OBJS = $(SRCS:.c=.o)
NAME = libftprintf.a

all: $(NAME)

$(NAME): $(OBJS)
	ar rcs $(NAME) $(OBJS)

%.o: %.c ft_printf.h libft.h
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	rm -f *.o && rm -f */*.o

fclean: clean
	rm -f $(NAME)

bonus: $(BONUS_OBJ) $(NAME)
	ar d $(NAME) ft_printf.o
	ar x libft.a
	ar rcs $(NAME) *.o */*.o

test: $(NAME) main.c
	 cc -Wall -Wextra -Wno-format -Wno-format-security -Wno-format-extra-args -Wno-overflow main.c libftprintf.a libft.a -o tester && ./tester

re: fclean all

.PHONY: all fclean bonus clean re
